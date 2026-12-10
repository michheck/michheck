import unittest
from unittest.mock import patch, MagicMock
from signals import openings

class SignalTests(unittest.TestCase):
    def test_invalid_board(self):
        with self.assertRaises(ValueError):
            openings("../private")
    @patch("signals.urllib.request.urlopen")
    def test_public_board(self, fetch):
        response=MagicMock()
        response.read.return_value='{"jobs":[{"title":"Engineer","absolute_url":"https://example.com/job","updated_at":"2026-01-01"}]}'
        fetch.return_value.__enter__.return_value=response
        self.assertEqual(openings("demo")[0]["title"],"Engineer")
        fetch.assert_called_once_with("https://boards-api.greenhouse.io/v1/boards/demo/jobs",timeout=15)
if __name__=="__main__":
    unittest.main()
