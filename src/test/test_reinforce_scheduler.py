import unittest
from reinforce_scheduler import ReinforceScheduler

class TestReinforceScheduler(unittest.TestCase):

    def setUp(self):
        self.scheduler = ReinforceScheduler()

    def test_initial_state(self):
        self.assertEqual(self.scheduler.state, 'initial')

    def test_schedule_action(self):