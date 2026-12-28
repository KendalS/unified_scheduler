import unittest
from datetime import datetime, timedelta

from unified_scheduler.setup.demo import _assign_demo_crew_and_windows


CREW_16 = [
    "Aiden Kowalski",
    "Chloe Mercer",
    "Dev Patel",
    "Elena Rostova",
    "Freya Lindqvist",
    "Hannah O'Connor",
    "Jordan Kerr",
    "Liam Henderson",
    "Liam Vance",
    "Marcus Thorne",
    "Mateo Silveira",
    "Noah Callaghan",
    "Samir Patel",
    "Soren Lindholm",
    "Tariq Al-Mansoor",
    "Toby Callahan",
]


class TestDemoTaskPreparation(unittest.TestCase):
    def test_full_crew_windows_and_same_day_packing(self):
        tasks = _demo_tasks()
        _assign_demo_crew_and_windows(tasks, CREW_16)

        self.assertEqual({task["assigned_employee"] for task in tasks}, set(CREW_16))
        self.assertEqual(tasks[1]["assigned_employee"], tasks[2]["assigned_employee"])
        self.assertEqual(tasks[6]["assigned_employee"], tasks[7]["assigned_employee"])
        self.assertTrue({"Marcus Thorne", "Mateo Silveira", "Noah Callaghan"}.issubset(
            {task["assigned_employee"] for task in tasks}
        ))

        self.assertEqual(tasks[0]["arrival_start_dt"], datetime(2026, 6, 1, 7, 30))
        self.assertEqual(tasks[0]["arrival_end_dt"], datetime(2026, 6, 1, 8, 30))
        self.assertEqual(tasks[0]["hard_finish_dt"], datetime(2026, 6, 1, 9, 30))

    def test_six_person_preset_also_packs_two_tasks_per_day(self):
        crew = [f"Crew {index}" for index in range(6)]
        tasks = _demo_tasks()
        _assign_demo_crew_and_windows(tasks, crew)

        self.assertEqual({task["assigned_employee"] for task in tasks}, set(crew))
        self.assertEqual(tasks[1]["assigned_employee"], tasks[2]["assigned_employee"])
        self.assertEqual(tasks[6]["assigned_employee"], tasks[7]["assigned_employee"])


def _demo_tasks():
    base = datetime(2026, 6, 1)
    tasks = [
        {
            "scheduled_start_dt": (base + timedelta(days=index)).replace(hour=8).isoformat(sep=" "),
            "scheduled_end_dt": (base + timedelta(days=index)).replace(hour=9).isoformat(sep=" "),
        }
        for index in range(18)
    ]
    tasks[1]["scheduled_start_dt"] = "2026-06-02 08:00:00"
    tasks[1]["scheduled_end_dt"] = "2026-06-02 12:00:00"
    tasks[2]["scheduled_start_dt"] = "2026-06-02 13:00:00"
    tasks[2]["scheduled_end_dt"] = "2026-06-02 16:00:00"
    tasks[6]["scheduled_start_dt"] = "2026-06-07 09:00:00"
    tasks[6]["scheduled_end_dt"] = "2026-06-07 12:00:00"
    tasks[7]["scheduled_start_dt"] = "2026-06-07 13:00:00"
    tasks[7]["scheduled_end_dt"] = "2026-06-07 16:30:00"
    return tasks


if __name__ == "__main__":
    unittest.main()
