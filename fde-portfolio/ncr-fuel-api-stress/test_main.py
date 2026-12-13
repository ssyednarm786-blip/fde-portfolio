import unittest
from main import run

class T(unittest.TestCase):
    def test_1000_sales(self):
        self.assertEqual(run([10] * 1000).count(200), 1000)
    def test_invalid_sale(self):
        self.assertEqual(run([0]), [400])


if __name__ == "__main__":
    unittest.main()
