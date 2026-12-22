import unittest

from two_sum import two_sum_indices


class TwoSumIndicesTests(unittest.TestCase):
    def test_finds_pair(self):
        self.assertEqual(two_sum_indices([2, 7, 11, 15], 9), (0, 1))

    def test_uses_different_equal_values(self):
        self.assertEqual(two_sum_indices([3, 3], 6), (0, 1))

    def test_does_not_reuse_same_element(self):
        self.assertIsNone(two_sum_indices([4], 8))

    def test_missing_pair_returns_none(self):
        self.assertIsNone(two_sum_indices([1, 2, 4], 10))

    def test_supports_negative_values(self):
        self.assertEqual(two_sum_indices([-3, 4, 1], -2), (0, 2))

    def test_duplicate_candidates_use_first_seen_index(self):
        self.assertEqual(two_sum_indices([1, 1, 4], 5), (0, 2))


if __name__ == "__main__":
    unittest.main()
