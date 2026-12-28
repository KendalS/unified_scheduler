import frappe
from frappe.utils import today, add_days, cint
from datetime import datetime, timedelta

EXTRA = [("DEMO-EMP-13","Aiden","Kowalski"),("DEMO-EMP-14","Freya","Lindqvist"),("DEMO-EMP-15","Tariq","Al-Mansoor"),("DEMO-EMP-16","Hannah","O'Connor")]
CREW_ASSIGNMENTS_6 = (0, 1, 1, 2, 3, 4, 5, 5, 2, 4, 5, 3, 3, 5, 5, 0, 0, 4)
CREW_ASSIGNMENTS_16 = (0, 1, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)


def _assign_demo_crew_and_windows(tasks, crew):
    if not crew:
        frappe.throw("Seed demo data requires at least one active employee.")

    assignments = CREW_ASSIGNMENTS_6 if len(crew) <= 6 else CREW_ASSIGNMENTS_16
    for index, task in enumerate(tasks):
        task["assigned_employee"] = crew[assignments[index % len(assignments)] % len(crew)]
        start = datetime.fromisoformat(task["scheduled_start_dt"])
        end = datetime.fromisoformat(task["scheduled_end_dt"])
        day_open = start.replace(hour=7, minute=30, second=0, microsecond=0)
        day_close = end.replace(hour=17, minute=0, second=0, microsecond=0)
        task["arrival_start_dt"] = max(day_open, start - timedelta(minutes=30))
        task["arrival_end_dt"] = start + timedelta(minutes=30)
        task["hard_finish_dt"] = min(end + timedelta(minutes=30), day_close)

@frappe.whitelist()
def seed_demo_data(preset="All 4 Combined", crew_size=None):
    frappe.only_for("System Manager")
    sz = 6 if cint(crew_size or frappe.db.get_single_value("Scheduler Settings", "demo_crew_size") or 16) <= 6 else 16
    for z in ["Inner Metro", "North District", "West Industrial", "South Harbour"]:
        if not frappe.db.exists("Territory", z): frappe.get_doc({"doctype": "Territory", "territory_name": z, "is_group": 0}).insert(ignore_permissions=True)
    comp = frappe.defaults.get_user_default("Company") or frappe.db.get_single_value("Global Defaults", "default_company")
    if sz == 16:
        for code, fn, ln in EXTRA:
            if not frappe.db.exists("Employee", {"employee_number": code}):
                e = frappe.get_doc({"doctype": "Employee", "first_name": fn, "last_name": ln, "employee_number": code, "status": "Active", "company": comp, "gender": "Prefer not to say", "date_of_birth": "1990-01-01", "date_of_joining": "2024-01-01", "show_on_default_schedule": 1})
                e.flags.ignore_mandatory = True; e.insert(ignore_permissions=True)
    emps = [e.name for e in frappe.get_all("Employee", filters={"status": "Active"}, order_by="employee_name asc")]
    act = emps[:sz]
    for i, eid in enumerate(emps): frappe.db.set_value("Employee", eid, "show_on_default_schedule", int(i < sz), update_modified=False)
    for t in frappe.get_all("Task", filters={"idempotency_key": ["like", "DEMO-V%"]}, pluck="name"):
        frappe.db.delete("Schedule Change Log", {"task": t}); frappe.delete_doc("Task", t, force=1, ignore_permissions=True)
    d0, d1, d2, d3, d4 = today(), add_days(today(), 1), add_days(today(), 2), add_days(today(), 3), add_days(today(), 4)
    tasks = [
        {"subject": "CNC Panel Batch #104 - Custom Joinery", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d0} 08:00:00", "scheduled_end_dt": f"{d0} 12:00:00", "budgeted_hours": 4.0, "status": "Working"},
        {"subject": "Laser-Cut Steel Bar Frames & Jig Weld", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d1} 08:00:00", "scheduled_end_dt": f"{d1} 12:00:00", "budgeted_hours": 4.0, "status": "Open"},
        {"subject": "Powder Coat Cure & Brass Plinth Assembly", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d1} 13:00:00", "scheduled_end_dt": f"{d1} 16:00:00", "budgeted_hours": 3.0, "status": "Open"},
        {"subject": "Acoustic Slatted Timber Batch (48 m2)", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d2} 07:30:00", "scheduled_end_dt": f"{d2} 13:30:00", "budgeted_hours": 6.0, "status": "Open"},
        {"subject": "Under-Bar LED & Glycol Harness Looming", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d2} 09:00:00", "scheduled_end_dt": f"{d2} 14:00:00", "budgeted_hours": 5.0, "status": "Open"},
        {"subject": "Modular Truss Spigot Machining Run #22", "work_stream": "Build", "service_zone": "West Industrial", "scheduled_start_dt": f"{d3} 08:00:00", "scheduled_end_dt": f"{d3} 14:00:00", "budgeted_hours": 6.0, "status": "Open"},
        {"subject": "Town Hall - Sprung Floor & Mirror Wall", "work_stream": "Install", "service_zone": "Inner Metro", "scheduled_start_dt": f"{d0} 09:00:00", "scheduled_end_dt": f"{d0} 12:00:00", "budgeted_hours": 3.0, "status": "Open"},
        {"subject": "Barangaroo Lobby - Acoustic Feature Ceiling", "work_stream": "Install", "service_zone": "Inner Metro", "scheduled_start_dt": f"{d0} 13:00:00", "scheduled_end_dt": f"{d0} 16:30:00", "budgeted_hours": 3.5, "status": "Open"},
        {"subject": "Harbour Pavilion - Curved Counter Fitout", "work_stream": "Install", "service_zone": "South Harbour", "scheduled_start_dt": f"{d1} 09:30:00", "scheduled_end_dt": f"{d1} 14:30:00", "budgeted_hours": 5.0, "status": "Open"},
        {"subject": "North Shore Medical - Reception Joinery Install", "work_stream": "Install", "service_zone": "North District", "scheduled_start_dt": f"{d2} 08:30:00", "scheduled_end_dt": f"{d2} 13:30:00", "budgeted_hours": 5.0, "status": "Open"},
        {"subject": "Civic Atrium - Suspended Baffle Rigging", "work_stream": "Install", "service_zone": "South Harbour", "scheduled_start_dt": f"{d3} 09:00:00", "scheduled_end_dt": f"{d3} 15:00:00", "budgeted_hours": 6.0, "status": "Open"},
        {"subject": "Quarterly Rigging & Track Safety Audit", "work_stream": "Maintain", "service_zone": "North District", "scheduled_start_dt": f"{d1} 08:30:00", "scheduled_end_dt": f"{d1} 11:00:00", "budgeted_hours": 2.5, "status": "Open"},
        {"subject": "Chatswood Auditorium - Motor Hoist Load Test", "work_stream": "Maintain", "service_zone": "North District", "scheduled_start_dt": f"{d1} 12:00:00", "scheduled_end_dt": f"{d1} 15:00:00", "budgeted_hours": 3.0, "status": "Open"},
        {"subject": "AS/NZS 3760 Electrical Tag & Glycol Flush", "work_stream": "Maintain", "service_zone": "Inner Metro", "scheduled_start_dt": f"{d2} 09:00:00", "scheduled_end_dt": f"{d2} 12:00:00", "budgeted_hours": 3.0, "status": "Open"},
        {"subject": "Operable Wall Acoustic Seal Replacement", "work_stream": "Maintain", "service_zone": "South Harbour", "scheduled_start_dt": f"{d2} 13:00:00", "scheduled_end_dt": f"{d2} 16:00:00", "budgeted_hours": 3.0, "status": "Open"},
        {"subject": "CNC Spindle Calibration & Dust Extractor PM", "work_stream": "Maintain", "service_zone": "West Industrial", "scheduled_start_dt": f"{d4} 08:00:00", "scheduled_end_dt": f"{d4} 12:00:00", "budgeted_hours": 4.0, "status": "Open"},
        {"subject": "[PREP] Acoustic Stage Deck (24 pcs)", "work_stream": "Rent", "service_zone": "West Industrial", "scheduled_start_dt": f"{d0} 13:00:00", "scheduled_end_dt": f"{d0} 15:30:00", "budgeted_hours": 2.5, "status": "Completed"},
        {"subject": "[DELIVERY] Civic Centre AV Truss Run", "work_stream": "Rent", "service_zone": "South Harbour", "scheduled_start_dt": f"{d1} 08:30:00", "scheduled_end_dt": f"{d1} 10:30:00", "budgeted_hours": 2.0, "status": "Open"},
    ]
    _assign_demo_crew_and_windows(tasks, act)
    for i, t in enumerate(tasks): frappe.get_doc({"doctype": "Task", "idempotency_key": f"DEMO-V10-{d0}-{i}", "source_actor": "System Rule", "exp_start_date": t["scheduled_start_dt"], "exp_end_date": t["scheduled_end_dt"], **t}).insert(ignore_permissions=True)
    frappe.db.set_single_value("Scheduler Settings", {"demo_data_installed": 1, "demo_prompt_dismissed": 1, "demo_crew_size": str(sz)})
    frappe.db.commit()
    return {"status": "ok", "created": len(tasks), "crew_count": len(act), "preset": preset}
@frappe.whitelist()
def delete_demo_data():
    frappe.only_for("System Manager")
    project_names = set()
    if frappe.db.exists("DocType", "Project"):
        project_filters = []
        for field in ["name", "project_name"]:
            if frappe.db.has_column("Project", field):
                project_filters.extend(
                    [[field, "like", pattern] for pattern in ("%DEMO%", "%TEST%")]
                )
        if project_filters:
            project_names.update(
                frappe.get_all("Project", or_filters=project_filters, pluck="name")
            )

    reservation_names = []
    reservation_projects = []
    if frappe.db.exists("DocType", "Rental Reservation"):
        reservation_filters = []
        if frappe.db.has_column("Rental Reservation", "is_demo_data"):
            reservation_filters.append(["is_demo_data", "=", 1])
        reservation_filters.extend(
            [["name", "like", pattern] for pattern in ("%DEMO%", "%TEST%")]
        )
        reservation_names = frappe.get_all(
            "Rental Reservation",
            or_filters=reservation_filters,
            pluck="name",
        )
        if reservation_names and frappe.db.has_column("Rental Reservation", "project"):
            reservation_projects = frappe.get_all(
                "Rental Reservation",
                filters={"name": ["in", reservation_names]},
                pluck="project",
            )
            project_names.update(name for name in reservation_projects if name)

    employee_filters = []
    for field in ["employee_number", "employee_name", "first_name", "last_name"]:
        if frappe.db.has_column("Employee", field):
            employee_filters.extend(
                [[field, "like", pattern] for pattern in ("%DEMO%", "%TEST%")]
            )
    if frappe.db.has_column("Employee", "employee_number"):
        employee_filters.extend(
            [["employee_number", "=", code] for code, _, _ in EXTRA]
        )
    employee_names = (
        frappe.get_all("Employee", or_filters=employee_filters, pluck="name")
        if employee_filters
        else []
    )

    task_filters = []
    for field, pattern in [
        ("idempotency_key", "DEMO-V%"),
        ("idempotency_key", "%DEMO%"),
        ("idempotency_key", "%TEST%"),
        ("subject", "%DEMO%"),
        ("subject", "%TEST%"),
        ("project", "%DEMO%"),
        ("project", "%TEST%"),
    ]:
        if frappe.db.has_column("Task", field):
            task_filters.append([field, "like", pattern])
    if project_names and frappe.db.has_column("Task", "project"):
        task_filters.append(["project", "in", list(project_names)])
    if employee_names and frappe.db.has_column("Task", "assigned_employee"):
        task_filters.append(["assigned_employee", "in", employee_names])
    if reservation_names and frappe.db.has_column("Task", "rental_reservation"):
        task_filters.append(["rental_reservation", "in", reservation_names])
    tasks = (
        frappe.get_all("Task", or_filters=task_filters, pluck="name")
        if task_filters
        else []
    )
    for name in tasks:
        if frappe.db.exists("DocType", "Schedule Change Log"):
            frappe.db.delete("Schedule Change Log", {"task": name})
        project = frappe.db.get_value("Task", name, "project")
        if project and not frappe.db.exists("Project", project):
            frappe.db.set_value("Task", name, "project", None, update_modified=False)
        frappe.delete_doc(
            "Task",
            name,
            force=True,
            ignore_permissions=True,
            delete_permanently=True,
        )

    rental_result = {}
    if "equipment_rental" in frappe.get_installed_apps():
        purge_rental_demo_data = frappe.get_attr(
            "equipment_rental.demo.purge_rental_demo_data"
        )
        rental_result = purge_rental_demo_data(silent=True)

    deleted_projects = rental_result.get("projects", 0)
    if frappe.db.exists("DocType", "Rental Reservation"):
        for name in reservation_names:
            if not frappe.db.exists("Rental Reservation", name):
                continue
            doc = frappe.get_doc("Rental Reservation", name)
            if getattr(doc, "docstatus", 0) == 1:
                doc.cancel()
            frappe.delete_doc(
                "Rental Reservation",
                name,
                force=True,
                ignore_permissions=True,
                delete_permanently=True,
            )

    if frappe.db.exists("DocType", "Project"):
        project_names.update(
            frappe.get_all(
                "Project",
                or_filters=[
                    [field, "like", pattern]
                    for field in ["name", "project_name"]
                    if frappe.db.has_column("Project", field)
                    for pattern in ("%DEMO%", "%TEST%")
                ],
                pluck="name",
            )
        )
        for name in project_names:
            if frappe.db.exists("Project", name):
                frappe.delete_doc(
                    "Project",
                    name,
                    force=True,
                    ignore_permissions=True,
                    delete_permanently=True,
                )
                deleted_projects += 1

    for name in employee_names:
        if not frappe.db.exists("Employee", name):
            continue
        frappe.delete_doc(
            "Employee",
            name,
            force=True,
            ignore_permissions=True,
            delete_permanently=True,
        )

    frappe.db.set_single_value("Scheduler Settings", {"demo_data_installed": 0, "demo_prompt_dismissed": 1})
    frappe.db.commit()
    return {
        "status": "ok",
        "deleted": len(tasks),
        "deleted_projects": deleted_projects,
        "deleted_employees": len(employee_names),
        "rental_data": rental_result,
    }

@frappe.whitelist()
def dismiss_demo_prompt():
    frappe.db.set_single_value("Scheduler Settings", "demo_prompt_dismissed", 1)
    frappe.db.commit()
    return {"status": "ok"}
