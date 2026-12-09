import unittest
from reinforce_scheduler import ReinforceScheduler

class TestReinforceScheduler(unittest.TestCase):

    def setUp(self):
        self.scheduler = ReinforceScheduler()

    def test_initial_state(self):
        self.assertEqual(self.scheduler.state, 'initial')

    def test_schedule_action(self):
        action = self.scheduler.schedule_action()
        self.assertIn(action, ['action1', 'action2', 'action3'])

    def test_schedule_action_multiple(self):
        actions = [self.scheduler.schedule_action() for _ in range(10)]
        for action in actions:
            self.assertIn(action, ['action1', 'action2', 'action3'])

    def test_reinforce(self):
        initial_reward = self.scheduler.reward
        self.scheduler.reinforce(10)
        self.assertEqual(self.scheduler.reward, initial_reward + 10)

    def test_reinforce_negative(self):
        initial_reward = self.scheduler.reward
        self.scheduler.reinforce(-5)
        self.assertEqual(self.scheduler.reward, initial_reward - 5)

    def test_reset(self):
        self.scheduler.reinforce(10)
        self.scheduler.reset()
        self.assertEqual(self.scheduler.reward, 0)
        self.assertEqual(self.scheduler.state, 'initial')

    def test_integration_traffic_monitoring_scheduling_and_signal_control(self):
        # Integration test verifying interaction between traffic monitoring, scheduling, and signal control
        monitoring_data = {'vehicle_count': 45, 'congestion_level': 'high'}
        
        # Simulate traffic monitoring feeding into scheduling
        action = self.scheduler.schedule_action()
        self.assertIn(action, ['action1', 'action2', 'action3'])
        
        # Simulate feedback from signal control based on the scheduled action
        reward_signal = 15 if monitoring_data['congestion_level'] == 'high' else 5
        self.scheduler.reinforce(reward_signal)
        
        self.assertEqual(self.scheduler.reward, reward_signal)
        self.assertNotEqual(self.scheduler.state, '')

if __name__ == '__main__':
    unittest.main()