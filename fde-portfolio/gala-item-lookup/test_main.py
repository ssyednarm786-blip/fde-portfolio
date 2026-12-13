import unittest
from main import find

class T(unittest.TestCase):
    def test_find(self):
        self.assertEqual([r["id"] for r in find("sample.csv", " SEED ")], ["1", "3"])
        self.assertEqual(find("sample.csv", "rocket"), [])


if __name__ == "__main__":
    unittest.main()
