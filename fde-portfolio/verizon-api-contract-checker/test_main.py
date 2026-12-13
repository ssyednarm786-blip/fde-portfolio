import unittest
from main import check

class T(unittest.TestCase):
    def test_good(self):
        self.assertEqual(check({"line_id": "1", "plan": "basic", "active": True, "data_gb": 5}), [])
    def test_bad(self):
        self.assertEqual(check({"line_id": 1, "plan": "basic", "active": True}),
                         ["wrong type: line_id", "missing: data_gb"])


if __name__ == "__main__":
    unittest.main()
