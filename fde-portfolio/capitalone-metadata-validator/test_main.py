import unittest
from main import validate, ROWS

class T(unittest.TestCase):
    def test_finds_each_problem(self):
        self.assertEqual(validate(ROWS), {"duplicate": ["customer_id"],
                         "no_owner": ["balance"], "bad_type": ["opened"]})


if __name__ == "__main__":
    unittest.main()
