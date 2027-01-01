import unittest
from unittest.mock import MagicMock
from src.traffic_monitor import TrafficMonitor

class TestTrafficMonitorErrorHandling(unittest.TestCase):
    def test_corrupted_or_dropped_frame_handling(self):
        monitor = TrafficMonitor()
        
        # Simulate a corrupted frame (e.g., None or empty data)
        corrupted_frame = None
        
        # Verify that passing a corrupted frame does not crash the monitor
        try:
            result = monitor.process_frame(corrupted_frame)
            self.assertFalse(result)
        except Exception as e:
            self.fail(f"TrafficMonitor crashed on corrupted frame with exception: {e}")

if __name__ == '__main__':
    unittest.main()