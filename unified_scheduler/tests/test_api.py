import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch

import frappe

from unified_scheduler import api
from unified_scheduler.scheduler import effective_task_code_mappings


class TestAutoScheduleAssignment(unittest.TestCase):
    def test_weekly_load_beats_alphabetical_order_when_both_have_open_slots(self):
        today = datetime.now().date()
        preferred_day = today + timedelta(days=(7 - today.weekday()) % 7 + 2)
        existing_day = preferred_day - timedelta(days=1)
        employees = [
            frappe._dict(name="Aiden", department="Fabrication", designation=""),
            frappe._dict(name="Zoe", department="Fabrication", designation=""),
        ]
        task = frappe._dict(
            name="TASK-NEW",
            subject="[FAB] New fabrication work",
            status="Open",
            work_stream="Build",
            exp_start_date=datetime.combine(preferred_day, datetime.min.time()).replace(hour=10),
            expected_time=1,
        )
        existing = frappe._dict(
            name="TASK-EXISTING",
            subject="[FAB] Earlier fabrication work",
            status="Open",
            assigned_employee="Aiden",
            scheduled_start_dt=datetime.combine(existing_day, datetime.min.time()).replace(hour=8),
            scheduled_end_dt=datetime.combine(existing_day, datetime.min.time()).replace(hour=9),
            service_zone="A",
        )
        metadata = Mock()
        metadata.has_field.return_value = True

        with (
            patch.object(api.frappe, "get_all", side_effect=[employees, [task], [existing], [existing]]),
            patch.object(api.frappe, "get_meta", return_value=metadata),
            patch.object(api, "_open_weekdays", return_value={day: True for day in api.DAY_NAMES}),
            patch.object(api, "_get_task_code_mappings", return_value=effective_task_code_mappings()),
            patch.object(api, "now_datetime", return_value=datetime.now()),
            patch.object(api, "apply_schedule_mutation") as mutate,
        ):
            result = api.auto_schedule_tomorrow_plus(["TASK-NEW"])

        self.assertEqual(result, {"scheduled": 1})
        self.assertEqual(mutate.call_args.args[0], "TASK-NEW")
        self.assertEqual(mutate.call_args.args[1]["assigned_employee"], "Zoe")


if __name__ == "__main__":
    unittest.main()
