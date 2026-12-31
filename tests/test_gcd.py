import unittest

from gcd import gcd


class GcdTests(unittest.TestCase):
    def test_coprime_values(self):
        self.assertEqual(gcd(14, 25), 1)

    def test_common_factor(self):
        self.assertEqual(gcd(54, 24), 6)

    def test_zero_arguments(self):
        self.assertEqual(gcd(0, 9), 9)
        self.assertEqual(gcd(9, 0), 9)

    def test_both_zero(self):
        self.assertEqual(gcd(0, 0), 0)

    def test_negative_inputs_return_nonnegative_result(self):
        self.assertEqual(gcd(-48, 18), 6)
        self.assertEqual(gcd(-12, -8), 4)

    def test_equal_inputs(self):
        self.assertEqual(gcd(7, 7), 7)


if __name__ == "__main__":
    unittest.main()
