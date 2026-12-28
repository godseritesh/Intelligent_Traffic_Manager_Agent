import unittest
from datetime import datetime, timedelta
from src.schedule import TrafficSchedule

class TestTrafficSchedule(unittest.TestCase):
    def setUp(self):
        self.schedule = TrafficSchedule()

    def test_add_and_get_schedule(self):
        self.schedule.add_event("intersection_1", "08:00", "09:00", "peak")
        event = self.schedule.get_event("intersection_1", "08:00")
        self.assertEqual(event, "peak")

    def test_remove_schedule(self):
        self.schedule.add_event("intersection_1", "08:00", "09:00", "peak")
        self.schedule.remove_event("intersection_1", "08:00")
        event = self.schedule.get_event("intersection_1", "08:00")
        self.assertIsNone(event)

if __name__ == "__main__":
    unittest.main()