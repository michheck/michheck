import unittest
from server import hiring_funnel, boolean_group

class UtilityTests(unittest.TestCase):
    def test_funnel(self):
        self.assertEqual(hiring_funnel(2,.5,.5,.5,.5),{"hires":2,"offers":4,"final_interviews":8,"screens":16,"prospects":32})
    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            hiring_funnel(2,0,.5,.5,.5)
    def test_boolean(self):
        self.assertEqual(boolean_group(["Python","Go"]),'("Python" OR "Go")')
    def test_empty(self):
        self.assertEqual(boolean_group([]),"")
if __name__=="__main__":
    unittest.main()
