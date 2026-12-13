import unittest
from main import click_score

class T(unittest.TestCase):
    def test_score_updates(self):
        self.assertEqual(click_score(5), 5)


if __name__ == "__main__":
    unittest.main()
