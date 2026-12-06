import unittest

from poker.strategy import call_ev, required_equity, recommend_action

class TestSimulator(unittest.TestCase):

    def test_call_ev(self):
        self.assertEqual(call_ev(0.25, 120, 30), 7.5)

    def test_required_equity(self):
        self.assertEqual(required_equity(120, 30), 0.2)
    
    def test_recommend_action_call(self):
        self.assertEqual(recommend_action(0.25, 120, 30), "call")

    def test_recommend_action_check(self):
        self.assertEqual(recommend_action(0.25, 120, 0), "check")
    
    def test_recommend_action_fold(self):
        self.assertEqual(recommend_action(0.25, 120, 40), "fold")
    

if __name__ == "__main__":
    unittest.main()