import unittest
from main import summarize

class T(unittest.TestCase):
    def test_counts(self):
        with open("sample.log") as f:
            self.assertEqual(summarize(f), [("payments", 2), ("form", 1)])


if __name__ == "__main__":
    unittest.main()
