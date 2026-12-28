import frappe
from frappe.utils import today, add_days, cint
EXTRA = [("DEMO-EMP-13","Aiden","Kowalski"),("DEMO-EMP-14","Freya","Lindqvist"),("DEMO-EMP-15","Tariq","Al-Mansoor"),("DEMO-EMP-16","Hannah","O'Connor")]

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
    w = lambda i: act[i % len(act)]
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
        {"subject": "[PREP] Acoustic Stage Deck (24 pcs)", "work_stream": "Rent", "service_zone": "West Industrial", "assigned_employee": w(8), "scheduled_start_dt": f"{d0} 13:00:00", "scheduled_end_dt": f"{d0} 15:30:00", "budgeted_hours": 2.5, "status": "Completed"},
        {"subject": "[DELIVERY] Civic Centre AV Truss Run", "work_stream": "Rent", "service_zone": "South Harbour", "scheduled_start_dt": f"{d1} 08:30:00", "scheduled_end_dt": f"{d1} 10:30:00", "budgeted_hours": 2.0, "status": "Open"},
    ]
    for i, t in enumerate(tasks): frappe.get_doc({"doctype": "Task", "idempotency_key": f"DEMO-V10-{d0}-{i}", "source_actor": "System Rule", "exp_start_date": t["scheduled_start_dt"], "exp_end_date": t["scheduled_end_dt"], **t}).insert(ignore_permissions=True)
    frappe.db.set_single_value("Scheduler Settings", {"demo_data_installed": 1, "demo_prompt_dismissed": 1, "demo_crew_size": str(sz)})
    frappe.db.commit()
    return {"status": "ok", "created": len(tasks), "crew_count": len(act), "preset": preset}
@frappe.whitelist()
def delete_demo_data():
    frappe.only_for("System Manager")
    ts = frappe.get_all("Task", filters={"idempotency_key": ["like", "DEMO-V%"]}, pluck="name")
    for t in ts:
        frappe.db.delete("Schedule Change Log", {"task": t})
        frappe.delete_doc("Task", t, force=1, ignore_permissions=True)
    for code, _, _ in EXTRA:
        eid = frappe.db.get_value("Employee", {"employee_number": code}, "name")
        if eid:
            frappe.db.set_value("Employee", eid, "show_on_default_schedule", 0, update_modified=False)
    frappe.db.set_single_value("Scheduler Settings", {"demo_data_installed": 0, "demo_prompt_dismissed": 1})
    frappe.db.commit()
    return {"status": "ok", "deleted": len(ts)}

@frappe.whitelist()
def dismiss_demo_prompt():
    frappe.db.set_single_value("Scheduler Settings", "demo_prompt_dismissed", 1)
    frappe.db.commit()
    return {"status": "ok"}
