import json
import frappe
from datetime import timedelta
from frappe.utils import getdate, get_datetime, add_days, cint, flt, now_datetime

STREAM_ORDER = {"Rent": 0, "Install": 1, "Build": 2, "Maintain": 3}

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
            veh = t.get("assigned_vehicle")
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
    fields = ["name", "subject", "status", "work_stream", "assigned_employee", "arrival_start_dt", "arrival_end_dt", "scheduled_start_dt", "scheduled_end_dt", "budgeted_hours", "est_travel_mins", "round_trip_mins", "assigned_vehicle", "service_zone", "rental_reservation", "project"]
    all_tasks = frappe.get_all("Task", filters={"status": ["not in", ["Cancelled"]]}, fields=fields, order_by="scheduled_start_dt asc")
    scheduled, unassigned = [], []
    for t in all_tasks:
        t["work_stream"] = t.get("work_stream") or "Build"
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
    return {"resources": resources, "tasks": vis, "unassigned": [t for t in unassigned if t.get("work_stream") in en], "enabled_streams": en}
@frappe.whitelist()
def apply_schedule_mutation(task_name, updates_dict, source_actor="Human UI"):
    updates = json.loads(updates_dict) if isinstance(updates_dict, str) else (updates_dict or {})
    doc = frappe.get_doc("Task", task_name)
    for k, v in updates.items():
        if hasattr(doc, k) and str(doc.get(k) or "") != str(v or ""):
            _log_change(task_name, k, doc.get(k), v, source_actor=source_actor)
            doc.set(k, v)
    if updates.get("scheduled_start_dt"):
        doc.exp_start_date = getdate(updates["scheduled_start_dt"])
    if updates.get("scheduled_end_dt"):
        doc.exp_end_date = getdate(updates["scheduled_end_dt"])
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    frappe.publish_realtime("rental_schedule_updated")
    return {"status": "ok", "task": doc.name}

@frappe.whitelist()
def auto_schedule_tomorrow_plus(task_names):
    names = json.loads(task_names) if isinstance(task_names, str) else (task_names or [])
    emps = [e.name for e in frappe.get_all("Employee", filters={"status": "Active", "show_on_default_schedule": 1}, order_by="employee_name asc")]
    if not emps:
        return {"scheduled": 0}
    tmrw = add_days(getdate(now_datetime()), 1)
    while tmrw.weekday() == 6:
        tmrw = add_days(tmrw, 1)

    # Track occupied intervals (sdt, edt) per employee across the week
    busy = {e: [] for e in emps}
    for t in frappe.get_all("Task", filters={"assigned_employee": ["in", emps], "status": ["not in", ["Completed", "Cancelled"]]}, fields=["assigned_employee", "scheduled_start_dt", "scheduled_end_dt"]):
        if t.scheduled_start_dt and t.scheduled_end_dt:
            busy[t.assigned_employee].append((get_datetime(t.scheduled_start_dt), get_datetime(t.scheduled_end_dt)))

    scheduled_cnt = 0
    for idx, tn in enumerate(names):
        if not frappe.db.exists("Task", tn):
            continue
        doc = frappe.get_doc("Task", tn)
        hrs = max(1.0, flt(doc.budgeted_hours or 2.0))
        ws = doc.work_stream or "Build"
        pref_dt = getdate(doc.scheduled_start_dt) if doc.scheduled_start_dt else tmrw
        if pref_dt < tmrw or pref_dt.weekday() == 6:
            pref_dt = tmrw

        best = None
        for day_off in range(5):
            cand_day = add_days(pref_dt, day_off)
            if cand_day.weekday() == 6:
                continue
            for emp in emps:
                day_slots = sorted([iv for iv in busy[emp] if getdate(iv[0]) == cand_day], key=lambda x: x[0])
                if not day_slots:
                    start_hr = 8.5 if ws in ("Install", "Maintain") else 8.0
                    sdt = get_datetime(f"{cand_day} 00:00:00") + timedelta(hours=start_hr)
                    trv = 0
                else:
                    last_end = day_slots[-1][1]
                    trv = 25 if ws in ("Install", "Maintain") else 0
                    sdt = last_end + timedelta(minutes=(trv if trv else 30))
                edt = sdt + timedelta(hours=hrs)
                if edt.hour + (edt.minute / 60.0) <= 17.5:
                    score = (day_off * 100) + len(day_slots) * 10 + emps.index(emp) * 0.01
                    if best is None or score < best[0]:
                        best = (score, emp, sdt, edt, trv, len(day_slots) == 0)
            if best:
                break

        if not best:
            continue
        _, emp, sdt, edt, trv, is_first = best
        upd = {
            "assigned_employee": emp,
            "scheduled_start_dt": sdt.strftime("%Y-%m-%d %H:%M:%S"),
            "scheduled_end_dt": edt.strftime("%Y-%m-%d %H:%M:%S"),
            "est_travel_mins": trv,
        }
        # Embed soft-start arrival window on unpinned first-of-day tasks (including FAB Build batches!)
        if is_first and not getattr(doc, "hard_start_dt", None):
            arr_s = sdt - timedelta(minutes=60 if ws == "Build" else 30)
            upd["arrival_start_dt"] = arr_s.strftime("%Y-%m-%d %H:%M:%S")
            upd["arrival_end_dt"] = sdt.strftime("%Y-%m-%d %H:%M:%S")
        apply_schedule_mutation(tn, upd, source_actor="System Rule")
        busy[emp].append((sdt, edt))
        scheduled_cnt += 1
    return {"scheduled": scheduled_cnt}

@frappe.whitelist()
def get_schedule_board(start_date=None, end_date=None, tv_mode=0):
    return get_dispatch_board_data(start_date=start_date, end_date=end_date, tv_mode=tv_mode)
