import unittest
from app import progression_sum


class TestProgression(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(progression_sum(0), 0)

    def test_one(self):
        self.assertEqual(progression_sum(1), 2)

    def test_three(self):
        self.assertEqual(progression_sum(3), 12)

    def test_five(self):
        self.assertEqual(progression_sum(5), 30)

    def test_negative(self):
        with self.assertRaises(ValueError):
            progression_sum(-1)


if __name__ == "__main__":
    unittest.main()