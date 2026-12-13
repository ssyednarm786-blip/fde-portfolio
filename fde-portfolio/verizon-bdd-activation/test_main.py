import unittest
from main import Activation

class T(unittest.TestCase):
    def setUp(self):
        self.service = Activation()  # Given a new service
    def test_activate_new_line(self):
        result = self.service.activate("5550100", "8" * 19)  # When
        self.assertEqual(result, "ACTIVE")  # Then
    def test_reject_duplicate(self):
        self.service.activate("5550100", "8" * 19)
        with self.assertRaises(ValueError):
            self.service.activate("5550100", "9" * 19)
    def test_reject_bad_sim(self):
        with self.assertRaises(ValueError):
            self.service.activate("5550100", "abc")


if __name__ == "__main__":
    unittest.main()
