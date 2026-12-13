import unittest
from main import run

class T(unittest.TestCase):
    def test_no_lost_updates(self):
        for bots in (100, 500):
            self.assertEqual(run(bots), bots * 50)


if __name__ == "__main__":
    unittest.main()
