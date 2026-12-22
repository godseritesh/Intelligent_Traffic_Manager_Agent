import unittest
from unittest.mock import patch, MagicMock
from src.traffic_monitor import TrafficMonitor

class TestTrafficMonitorErrorRecovery(unittest.TestCase):
    @patch('src.traffic_monitor.cv2.VideoCapture')
    def setUp(self, mock_video_capture):
        self.mock_cap = MagicMock()
        mock_video_capture.return_value = self.mock_cap
        self.monitor = TrafficMonitor("test_feed.mp4")

    @patch('src.traffic_monitor.time.sleep', return_value=None)
    def test_camera_feed_recovery(self, mock_sleep):
        self.mock_cap.read.side_effect = [
            (False, None),
            (False, None),
            (True, "mock_frame")
        ]
        
        frame = self.monitor.get_frame()
        self.assertEqual(frame, "mock_frame")
        self.assertGreaterEqual(self.mock_cap.read.call_count, 3)

    @patch('src.traffic_monitor.time.sleep', return_value=None)
    def test_resilient_exception_handling(self, mock_sleep):
        self.mock_cap.read.side_effect = [
            Exception("Camera connection lost"),
            (True, "recovered_frame")
        ]
        
        frame = self.monitor.get_frame()
        self.assertEqual(frame, "recovered_frame")

if __name__ == '__main__':
    unittest.main()