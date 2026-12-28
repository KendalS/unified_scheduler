import frappe
from unified_scheduler.scheduler import DEFAULT_TASK_CODE_MAPPINGS

DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]


def after_install(): after_migrate()


def after_migrate():
    if not frappe.db.exists("DocType", "Scheduler Settings"):
        return
    s = frappe.get_single("Scheduler Settings")
    if not s.operating_days:
        for d in DAYS:
            s.append("operating_days", {"day_of_week": d, "enabled": 0 if d=="Sunday" else 1, "start_time": "09:00:00" if d=="Saturday" else "07:30:00", "end_time": "12:00:00" if d=="Saturday" else "16:00:00"})
    if not s.get("task_code_mappings"):
        for code, mapping in DEFAULT_TASK_CODE_MAPPINGS.items():
            s.append(
                "task_code_mappings",
                {
                    "task_code": code,
                    "work_stream": mapping["work_stream"],
                    "badge_label": mapping["badge_label"],
                },
            )
    if "equipment_rental" in frappe.get_installed_apps(): s.enable_rental_integration = 1
    s.save(ignore_permissions=True); frappe.db.commit()
