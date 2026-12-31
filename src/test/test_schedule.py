import unittest
from unittest.mock import patch, MagicMock
from src.schedule import Intelligent_Traffic_Manager_Agent

class TestIntelligentTrafficManagerAgentVideoFailure(unittest.TestCase):
    @patch('cv2.VideoCapture')
    def test_video_capture_failure_handling(self, mock_video_capture):
        mock_cap = MagicMock()
        mock_cap.isOpened.return_value = False
        mock_video_capture.return_value = mock_cap

        agent = Intelligent_Traffic_Manager_Agent()
        
        with self.assertRaises((Exception, ValueError, RuntimeError)):
            agent.start_video_stream()

if __name__ == '__main__':
    unittest.main()