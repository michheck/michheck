import unittest
from unittest.mock import patch, MagicMock
from research import research

class ResearchTests(unittest.TestCase):
    def test_empty_sources(self):
        with self.assertRaises(ValueError):
            research("market",[])
    def test_invalid_depth(self):
        with self.assertRaises(ValueError):
            research("market",[{"url":"https://example.com","excerpt":"example"}],6)
    @patch.dict("os.environ",{"ANTHROPIC_MODEL":"mock-model"})
    @patch("research.Anthropic")
    def test_two_stage(self, client):
        call=client.return_value.messages.create
        call.side_effect=[MagicMock(content=[MagicMock(type="text",text="plan")]),MagicMock(content=[MagicMock(type="text",text="report [1]")])]
        self.assertEqual(research("market",[{"url":"https://example.com","excerpt":"example"}]),"report [1]")
        self.assertEqual(call.call_count,2)
if __name__=="__main__":
    unittest.main()
