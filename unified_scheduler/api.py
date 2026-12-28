import hashlib
import json
from datetime import time, timedelta

import frappe
from frappe.utils import getdate, get_datetime, add_days, cint, now_datetime
from unified_scheduler.scheduler import (
    candidate_load_score,
    effective_task_code_mappings,
    eligible_employees,
    employee_preference_rank,
    find_candidate_slot,
    resolve_task_mapping,
    task_duration_hours,
    task_time_window,
)

STREAM_ORDER = {"Rent": 0, "Install": 1, "Build": 2, "Maintain": 3}
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SCHEDULER_OPEN = time(7, 30)
SCHEDULER_CLOSE = time(17, 0)


def _get_task_code_mappings():
    configured = []
    if frappe.db.exists("DocType", "Scheduler Settings"):
        settings = frappe.get_cached_doc("Scheduler Settings")
        configured = settings.get("task_code_mappings") or []
    return effective_task_code_mappings(configured)


def _add_window_pin_fields(task):
    start = task.get("scheduled_start_dt") or task.get("exp_start_date")
    day = getdate(start) if start else getdate(now_datetime())
    window = task_time_window(task, day, task_duration_hours(task), SCHEDULER_OPEN, SCHEDULER_CLOSE)
    if not window:
        return
    for key, value in window.items():
        task[f"{key}_dt"] = value.strftime("%Y-%m-%d %H:%M:%S")


def _open_weekdays():
    weekdays = {name: name != "Sunday" for name in DAY_NAMES}
    if frappe.db.exists("DocType", "Scheduler Operating Day"):
        for row in frappe.get_all("Scheduler Operating Day", fields=["day_of_week", "enabled"]):
            if row.day_of_week:
                weekdays[row.day_of_week] = cint(row.enabled)
    return weekdays


def _week_start(day):
    return add_days(day, -day.weekday())


def _task_priority_rank(task):
    priority = str(task.get("priority_tier") or "").upper()
    return 0 if priority.startswith(("P1", "P2")) else 1


def _task_constraint_count(task):
    return sum(bool(task.get(field)) for field in ("arrival_start_dt", "arrival_end_dt", "hard_start_dt", "hard_finish_dt"))


def _stable_tie(*values):
    return hashlib.sha256("|".join(str(value) for value in values).encode()).hexdigest()


def _task_fields():
    fields = [
        "name", "subject", "status", "work_stream", "task_code", "priority_tier",
        "assigned_employee", "assigned_vehicle", "scheduled_vehicle",
        "scheduled_start_dt", "scheduled_end_dt", "exp_start_date", "exp_end_date",
        "arrival_start_dt", "arrival_end_dt", "hard_start_dt", "hard_finish_dt",
        "expected_time", "budgeted_hours", "duration_hrs", "est_travel_mins",
        "round_trip_mins", "service_zone",
    ]
    meta = frappe.get_meta("Task")
    return [field for field in fields if meta.has_field(field)]

def _log_change(task_name, field_name, old_val, new_val, source_actor="Human UI"):
    if not frappe.db.exists("DocType", "Schedule Change Log"):
        return
    try:
        frappe.get_doc({
            "doctype": "Schedule Change Log",
            "task": task_name,
            "field_changed": field_name,
            "old_value": str(old_val or ""),
            "new_value": str(new_val or ""),
            "source_actor": source_actor,
            "changed_at": now_datetime(),
        }).insert(ignore_permissions=True)
    except Exception:
        pass

def _apply_guardrails(tasks):
    op_days = {}
    if frappe.db.exists("DocType", "Scheduler Operating Day"):
        for r in frappe.get_all("Scheduler Operating Day", fields=["*"]):
            op_days[r.day_of_week] = r
    dow_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    veh_windows = {}
    for t in tasks:
        warns = []
        if t.get("scheduled_start_dt") and t.get("scheduled_end_dt") and t.get("status") != "Completed":
            sdt, edt = get_datetime(t["scheduled_start_dt"]), get_datetime(t["scheduled_end_dt"])
            arr_dt = get_datetime(t["arrival_start_dt"]) if t.get("arrival_start_dt") else sdt
            ws = t.get("work_stream") or ""
            is_rent = ws == "Rent" and "AWAITING RETURN" not in (t.get("subject") or "").upper()
            in_mins = int(round((t.get("round_trip_mins") or 60) / 2)) if is_rent else int(t.get("est_travel_mins") or 0)
            soft_mins = int((sdt - arr_dt).total_seconds() / 60) if arr_dt < sdt else 0
            eff_start = arr_dt - timedelta(minutes=in_mins)
            eff_end = edt + timedelta(minutes=(soft_mins if is_rent else 0))
            t["_eff_s"], t["_eff_e"] = eff_start, eff_end
            rule = op_days.get(dow_names[sdt.weekday()])
            if rule:
                if not cint(rule.get("enabled") if rule.get("enabled") is not None else rule.get("is_open", 1)):
                    warns.append("Closed Day")
                else:
                    ot = str((rule.get("start_time") or rule.get("open_time")) or "07:30:00")[:5]
                    ct = str((rule.get("end_time") or rule.get("close_time")) or "16:00:00")[:5]
                    if eff_start.strftime("%H:%M") < ot:
                        warns.append(f"Early Depart (<{ot})")
                    if eff_end.strftime("%H:%M") > ct:
                        warns.append(f"After Hours (>{ct})")
            veh = t.get("assigned_vehicle") or t.get("scheduled_vehicle")
            if veh:
                veh_windows.setdefault(veh, []).append(t)
        t["warnings"] = warns
    for veh, vtasks in veh_windows.items():
        vtasks.sort(key=lambda x: x.get("_eff_s") or now_datetime())
        for i in range(1, len(vtasks)):
            prev, curr = vtasks[i - 1], vtasks[i]
            if prev.get("_eff_e") and curr.get("_eff_s") and curr["_eff_s"] < prev["_eff_e"]:
                if f"Truck Clash ({veh})" not in prev["warnings"]:
                    prev["warnings"].append(f"Truck Clash ({veh})")
                if f"Truck Clash ({veh})" not in curr["warnings"]:
                    curr["warnings"].append(f"Truck Clash ({veh})")
    for t in tasks:
        t.pop("_eff_s", None); t.pop("_eff_e", None)
    return tasks

@frappe.whitelist()
def get_dispatch_board_data(start_date=None, end_date=None, tv_mode=0):
    s_dt = getdate(start_date) if start_date else getdate(now_datetime())
    e_dt = getdate(end_date) if end_date else add_days(s_dt, 1)
    resources = frappe.get_all(
        "Employee",
        filters={"status": "Active", "show_on_default_schedule": 1},
        fields=["name", "employee_name", "image"],
        order_by="employee_name asc",
    )
    fields = _task_fields() + ["rental_reservation", "project"]
    all_tasks = frappe.get_all("Task", filters={"status": ["not in", ["Cancelled"]]}, fields=fields, order_by="scheduled_start_dt asc")
    mappings = _get_task_code_mappings()
    scheduled, unassigned = [], []
    for t in all_tasks:
        task_mapping = resolve_task_mapping(t, mappings)
        t["task_code"] = task_mapping["task_code"]
        t["badge_label"] = task_mapping["badge_label"]
        t["work_stream"] = task_mapping["work_stream"]
        _add_window_pin_fields(t)
        if not t.get("assigned_employee"):
            if t.get("status") != "Completed":
                unassigned.append(t)
            continue
        sdt = getdate(t["scheduled_start_dt"]) if t.get("scheduled_start_dt") else None
        edt = getdate(t["scheduled_end_dt"]) if t.get("scheduled_end_dt") else sdt
        td = getdate(now_datetime())
        ov = bool(sdt and sdt < td and t.get("status") != "Completed" and not (t.get("subject") or "").upper().startswith("QUO") and (sdt >= add_days(td, -2) or "AWAITING RETURN" in (t.get("subject") or "").upper()))
        t["is_overdue"] = int(ov)
        if sdt and ((sdt <= e_dt and (edt or sdt) >= s_dt) or (ov and s_dt <= td <= e_dt)):
            scheduled.append(t)
    scheduled.sort(key=lambda x: (STREAM_ORDER.get(x.get("work_stream"), 9), str(x.get("scheduled_start_dt") or "")))
    unassigned.sort(key=lambda x: (STREAM_ORDER.get(x.get("work_stream"), 9), str(x.get("scheduled_start_dt") or "")))
    ss = frappe.get_cached_doc("Scheduler Settings") if frappe.db.exists("DocType", "Scheduler Settings") else frappe._dict()
    en = [s for s, f in [("Build","monitor_build"),("Rent","monitor_rent"),("Install","monitor_install"),("Maintain","monitor_maintain")] if cint(ss.get(f) if ss.get(f) is not None else 1)]
    vis = _apply_guardrails([t for t in scheduled if t.get("work_stream") in en])
    visible_employee_names = {employee.name for employee in resources}
    assigned_names = {task.get("assigned_employee") for task in vis} - visible_employee_names
    if assigned_names:
        resources.extend(
            frappe.get_all(
                "Employee",
                filters={"name": ["in", list(assigned_names)], "status": "Active"},
                fields=["name", "employee_name", "image"],
            )
        )
        resources.sort(key=lambda employee: employee.employee_name or "")
    mapping_rows = [
        {"task_code": code, "work_stream": mapping["work_stream"], "badge_label": mapping["badge_label"]}
        for code, mapping in mappings.items()
    ]
    return {
        "resources": resources,
        "tasks": vis,
        "unassigned": [t for t in unassigned if t.get("work_stream") in en],
        "enabled_streams": en,
        "task_code_mappings": mapping_rows,
    }
@frappe.whitelist()
def apply_schedule_mutation(task_name, updates_dict, source_actor="Human UI"):
    updates = json.loads(updates_dict) if isinstance(updates_dict, str) else (updates_dict or {})
    doc = frappe.get_doc("Task", task_name)
    for k, v in updates.items():
        if hasattr(doc, k) and str(doc.get(k) or "") != str(v or ""):
            _log_change(task_name, k, doc.get(k), v, source_actor=source_actor)
            doc.set(k, v)
    if updates.get("scheduled_start_dt"):
        doc.exp_start_date = get_datetime(updates["scheduled_start_dt"])
    if updates.get("scheduled_end_dt"):
        doc.exp_end_date = get_datetime(updates["scheduled_end_dt"])
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    frappe.publish_realtime("rental_schedule_updated")
    return {"status": "ok", "task": doc.name}

@frappe.whitelist()
def auto_schedule_tomorrow_plus(task_names):
    names = json.loads(task_names) if isinstance(task_names, str) else (task_names or [])
    names = list(dict.fromkeys(names))
    employees = frappe.get_all(
        "Employee",
        filters={"status": "Active"},
        fields=["name", "employee_name", "department", "designation", "skill_level"],
    )
    if not employees or not names:
        return {"scheduled": 0}

    open_days = _open_weekdays()
    if not any(open_days.values()):
        return {"scheduled": 0}
    tmrw = add_days(getdate(now_datetime()), 1)
    while not open_days.get(DAY_NAMES[tmrw.weekday()], False):
        tmrw = add_days(tmrw, 1)

    mappings = _get_task_code_mappings()
    fields = _task_fields()
    tasks = frappe.get_all(
        "Task",
        filters={"name": ["in", names], "status": ["not in", ["Completed", "Cancelled"]]},
        fields=fields,
    )
    if not tasks:
        return {"scheduled": 0}

    selected_names = {task.name for task in tasks}
    employee_names = [employee.name for employee in employees]
    existing = frappe.get_all(
        "Task",
        filters={"assigned_employee": ["in", employee_names], "status": ["not in", ["Cancelled"]]},
        fields=fields,
    )
    existing = [task for task in existing if task.name not in selected_names]
    vehicle_tasks = frappe.get_all(
        "Task",
        filters={"status": ["not in", ["Completed", "Cancelled"]]},
        fields=fields,
    )
    vehicle_tasks = [task for task in vehicle_tasks if task.name not in selected_names]
    for task in existing + vehicle_tasks:
        task_mapping = resolve_task_mapping(task, mappings)
        task["work_stream"] = task_mapping["work_stream"]

    busy = {employee: [] for employee in employee_names}
    weekly_load = {}
    daily_load = {}
    for task in existing:
        if not task.scheduled_start_dt or not task.scheduled_end_dt:
            continue
        start = get_datetime(task.scheduled_start_dt)
        end = get_datetime(task.scheduled_end_dt)
        duration = max(0.0, (end - start).total_seconds() / 3600.0)
        employee = task.assigned_employee
        week_key = (employee, _week_start(getdate(start)))
        day_key = (employee, getdate(start))
        weekly_load[week_key] = weekly_load.get(week_key, 0.0) + duration
        daily_load[day_key] = daily_load.get(day_key, 0.0) + duration
        if task.status != "Completed":
            busy[employee].append(dict(task))

    tasks = [dict(task) for task in tasks]
    for task in tasks:
        mapping = resolve_task_mapping(task, mappings)
        task["task_code"] = mapping["task_code"]
        task["work_stream"] = mapping["work_stream"]

    tasks.sort(
        key=lambda task: (
            _task_priority_rank(task),
            -_task_constraint_count(task),
            -task_duration_hours(task),
            _stable_tie(task.get("name")),
        )
    )
    scheduled_cnt = 0
    for task in tasks:
        duration = task_duration_hours(task)
        stream = task["work_stream"]
        crew = eligible_employees(employees, stream)
        if not crew:
            continue

        preferred_start = task.get("exp_start_date") or task.get("scheduled_start_dt")
        preferred_dt = get_datetime(preferred_start) if preferred_start else get_datetime(tmrw)
        preferred_day = max(getdate(preferred_dt), tmrw)
        hard_start = get_datetime(task.get("hard_start_dt")) if task.get("hard_start_dt") else None
        if hard_start and getdate(hard_start) > preferred_day:
            preferred_day = getdate(hard_start)
        candidate_days = []
        for day_offset in range(7):
            candidate_day = add_days(preferred_day, day_offset)
            if open_days.get(DAY_NAMES[candidate_day.weekday()], False):
                candidate_days.append(candidate_day)

        best = None
        for day_offset, candidate_day in enumerate(candidate_days):
            day_best = None
            for employee in crew:
                employee_name = employee.name
                day_tasks = busy[employee_name]
                slot = find_candidate_slot(
                    task,
                    candidate_day,
                    duration,
                    day_tasks,
                    vehicle_tasks,
                    opening=SCHEDULER_OPEN,
                    closing=SCHEDULER_CLOSE,
                )
                if not slot:
                    continue
                week_key = (employee_name, _week_start(candidate_day))
                day_key = (employee_name, candidate_day)
                role_rank = employee_preference_rank(employee, stream, task.get("priority_tier"))
                time_delta = abs((slot["scheduled_start_dt"] - preferred_dt).total_seconds()) if preferred_start else 0
                tie = (day_offset, time_delta, _stable_tie(task.get("name"), employee_name, candidate_day))
                score = candidate_load_score(
                    weekly_load.get(week_key, 0.0),
                    daily_load.get(day_key, 0.0),
                    role_rank,
                    tie,
                )
                if day_best is None or score < day_best[0]:
                    day_best = (score, employee_name, candidate_day, slot)
            if day_best:
                best = day_best
                break

        if not best:
            continue
        _, employee_name, candidate_day, slot = best
        start = slot["scheduled_start_dt"]
        end = slot["scheduled_end_dt"]
        updates = {
            "assigned_employee": employee_name,
            "scheduled_start_dt": start.strftime("%Y-%m-%d %H:%M:%S"),
            "scheduled_end_dt": end.strftime("%Y-%m-%d %H:%M:%S"),
            "est_travel_mins": slot["travel_before_mins"],
        }
        apply_schedule_mutation(task["name"], updates, source_actor="System Rule")

        assigned_task = dict(task)
        assigned_task.update(updates)
        busy[employee_name].append(assigned_task)
        if assigned_task.get("assigned_vehicle") or assigned_task.get("scheduled_vehicle"):
            vehicle_tasks.append(assigned_task)
        week_key = (employee_name, _week_start(candidate_day))
        day_key = (employee_name, candidate_day)
        weekly_load[week_key] = weekly_load.get(week_key, 0.0) + duration
        daily_load[day_key] = daily_load.get(day_key, 0.0) + duration
        scheduled_cnt += 1
    return {"scheduled": scheduled_cnt}

@frappe.whitelist()
def get_schedule_board(start_date=None, end_date=None, tv_mode=0):
    return get_dispatch_board_data(start_date=start_date, end_date=end_date, tv_mode=tv_mode)
