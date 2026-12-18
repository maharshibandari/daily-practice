import unittest

from binary_search import lower_bound


class LowerBoundTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(lower_bound([], 4), 0)

    def test_target_before_first_and_after_last(self):
        values = [2, 5, 8]
        self.assertEqual(lower_bound(values, 1), 0)
        self.assertEqual(lower_bound(values, 9), 3)

    def test_exact_match_returns_first_duplicate(self):
        self.assertEqual(lower_bound([1, 3, 3, 3, 7], 3), 1)

    def test_between_values(self):
        self.assertEqual(lower_bound([2, 5, 8], 6), 2)

    def test_all_values_are_below_target(self):
        self.assertEqual(lower_bound([1, 1, 1], 2), 3)


if __name__ == "__main__":
    unittest.main()
