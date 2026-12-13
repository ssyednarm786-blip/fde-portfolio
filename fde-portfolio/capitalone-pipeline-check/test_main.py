import unittest
from main import run

class T(unittest.TestCase):
    def test_dedupes(self):
        r = run([(1, "0.10"), (2, "0.20"), (1, "0.10")])
        self.assertEqual((r["unique"], r["duplicates"], str(r["total"])), (2, 1, "0.30"))


if __name__ == "__main__":
    unittest.main()
