import unittest
from datetime import date, datetime

from unified_scheduler.scheduler import (
    candidate_load_score,
    derive_task_code,
    effective_task_code_mappings,
    eligible_employees,
    employee_preference_rank,
    find_candidate_slot,
    resolve_task_mapping,
    task_duration_hours,
    task_time_window,
)


class TestTaskCodeMappings(unittest.TestCase):
    def test_defaults_aliases_and_configured_overrides(self):
        mappings = effective_task_code_mappings(
            [{"task_code": "INS", "work_stream": "Maintain", "badge_label": "MNT"}]
        )

        self.assertEqual(derive_task_code("[DELIVERY] Move equipment"), "DEL")
        self.assertEqual(derive_task_code("[DEMO] [INSTALL] Site work"), "INS")
        self.assertEqual(
            resolve_task_mapping({"subject": "[DEMO] [INSTALL] Site work"}, mappings),
            {"task_code": "INS", "badge_label": "MNT", "work_stream": "Maintain"},
        )
        self.assertEqual(mappings["FAB"]["work_stream"], "Build")

    def test_duration_uses_expected_time_then_duration_hours(self):
        self.assertEqual(task_duration_hours({"expected_time": 0, "duration_hrs": 3, "budgeted_hours": 4}), 3)


class TestCrewEligibility(unittest.TestCase):
    def test_specialists_and_fallback_pool(self):
        employees = [
            {"name": "Install Crew", "department": "Field Install", "designation": ""},
            {"name": "Ops", "department": "Operations", "designation": ""},
            {"name": "Workshop", "department": "Fabrication", "designation": ""},
        ]

        self.assertEqual([e["name"] for e in eligible_employees(employees, "Install")], ["Install Crew", "Ops"])
        fallback_crew = employees[1:] + [{"name": "Blank", "department": "", "designation": ""}]
        self.assertEqual([e["name"] for e in eligible_employees(fallback_crew, "Maintain")], ["Ops", "Blank"])
        operations_installer = {"name": "Ops Installer", "department": "Operations", "designation": "Install Technician"}
        self.assertEqual(eligible_employees([operations_installer], "Install"), [operations_installer])

    def test_senior_install_preference_and_load_rank(self):
        senior = {"designation": "Senior Installer", "skill_level": "Lead"}
        junior = {"designation": "Installer", "skill_level": "Tradesperson"}
        self.assertLess(employee_preference_rank(senior, "Install", "P1 Urgent"), employee_preference_rank(junior, "Install", "P1 Urgent"))
        self.assertLess(candidate_load_score(4, 2, 1, "b"), candidate_load_score(6, 0, 0, "a"))

    def test_stream_abbreviations_match_their_crew(self):
        for code, stream in (
            ("FAB", "Build"),
            ("INS", "Install"),
            ("MNT", "Maintain"),
            ("DEL", "Rent"),
            ("PCK", "Rent"),
            ("Preparation", "Build"),
            ("Check-In", "Rent"),
        ):
            with self.subTest(code=code):
                crew = [{"name": code, "department": code, "designation": ""}]
                self.assertEqual(eligible_employees(crew, stream), crew)


class TestTimeWindowsAndSlots(unittest.TestCase):
    def test_derives_expected_window_and_finish_from_duration(self):
        task = {
            "arrival_start_dt": "2026-05-04 08:00:00",
            "arrival_end_dt": "2026-05-04 10:00:00",
            "hard_start_dt": "2026-05-04 08:15:00",
            "hard_finish_dt": "2026-05-04 10:30:00",
            "exp_start_date": "2026-05-04 08:30:00",
            "scheduled_start_dt": "2026-05-04 09:00:00",
            "expected_time": 1,
        }
        window = task_time_window(task, date(2026, 5, 4), task_duration_hours(task))

        self.assertEqual(window["earliest_start"], datetime(2026, 5, 4, 8, 15))
        self.assertEqual(window["expected_start"], datetime(2026, 5, 4, 8, 30))
        self.assertEqual(window["latest_start"], datetime(2026, 5, 4, 9, 30))
        self.assertEqual(window["expected_finish"], datetime(2026, 5, 4, 9, 30))

    def test_expected_start_remains_the_task_expected_datetime(self):
        task = {
            "arrival_start_dt": "2026-05-04 08:00:00",
            "arrival_end_dt": "2026-05-04 10:00:00",
            "exp_start_date": "2026-05-04 07:30:00",
        }
        window = task_time_window(task, date(2026, 5, 4), 1)
        self.assertEqual(window["earliest_start"], datetime(2026, 5, 4, 8, 0))
        self.assertEqual(window["expected_start"], datetime(2026, 5, 4, 7, 30))
        self.assertEqual(window["latest_start"], datetime(2026, 5, 4, 10, 0))

    def test_finds_a_gap_and_respects_inter_site_travel(self):
        day = date(2026, 5, 4)
        task = {"work_stream": "Build", "service_zone": "C", "est_travel_mins": 25, "exp_start_date": "2026-05-04 11:00:00"}
        busy = [
            {"scheduled_start_dt": "2026-05-04 08:30:00", "scheduled_end_dt": "2026-05-04 10:30:00", "service_zone": "A"},
            {"scheduled_start_dt": "2026-05-04 13:30:00", "scheduled_end_dt": "2026-05-04 15:00:00", "service_zone": "B"},
        ]

        slot = find_candidate_slot(task, day, 1.5, busy)
        self.assertEqual(slot["scheduled_start_dt"], datetime(2026, 5, 4, 11, 0))
        self.assertEqual(slot["scheduled_end_dt"], datetime(2026, 5, 4, 12, 30))

    def test_day_bounds_include_depot_departure_and_return(self):
        day = date(2026, 5, 4)
        task = {"work_stream": "Build", "exp_start_date": "2026-05-04 07:30:00"}

        full_day_slot = find_candidate_slot(task, day, 8.5, [])
        self.assertEqual(full_day_slot["scheduled_start_dt"], datetime(2026, 5, 4, 8, 0))
        self.assertEqual(full_day_slot["scheduled_end_dt"], datetime(2026, 5, 4, 16, 30))
        self.assertIsNone(find_candidate_slot(task, day, 9, []))

    def test_rejects_vehicle_clash_and_packs_before_conflict(self):
        day = date(2026, 5, 4)
        task = {"work_stream": "Build", "assigned_vehicle": "Van 1", "exp_start_date": "2026-05-04 10:00:00"}
        vehicle_busy = [{
            "assigned_vehicle": "Van 1",
            "scheduled_start_dt": "2026-05-04 10:00:00",
            "scheduled_end_dt": "2026-05-04 11:00:00",
        }]

        slot = find_candidate_slot(task, day, 1, [], vehicle_busy)
        self.assertIsNotNone(slot)
        self.assertFalse(
            slot["scheduled_start_dt"] < datetime(2026, 5, 4, 11)
            and slot["scheduled_end_dt"] > datetime(2026, 5, 4, 10)
        )

    def test_vehicle_schedule_on_another_day_is_not_a_clash(self):
        day = date(2026, 5, 4)
        task = {"work_stream": "Build", "assigned_vehicle": "Van 1", "exp_start_date": "2026-05-04 10:00:00"}
        vehicle_busy = [{
            "assigned_vehicle": "Van 1",
            "scheduled_start_dt": "2026-05-05 10:00:00",
            "scheduled_end_dt": "2026-05-05 11:00:00",
        }]

        slot = find_candidate_slot(task, day, 1, [], vehicle_busy)
        self.assertEqual(slot["scheduled_start_dt"], datetime(2026, 5, 4, 10, 0))


if __name__ == "__main__":
    unittest.main()
