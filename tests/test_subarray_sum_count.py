import unittest

from subarray_sum_count import count_subarrays_with_sum


class CountSubarraysWithSumTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(count_subarrays_with_sum([], 0), 0)

    def test_positive_values(self):
        self.assertEqual(count_subarrays_with_sum([1, 1, 1], 2), 2)

    def test_negative_values(self):
        self.assertEqual(count_subarrays_with_sum([1, -1, 1], 1), 3)

    def test_zero_sum_with_repeated_prefixes(self):
        self.assertEqual(count_subarrays_with_sum([0, 0, 0], 0), 6)

    def test_single_pass_iterable(self):
        self.assertEqual(count_subarrays_with_sum(iter([3, 4, 7, 2, -3, 1, 4, 2]), 7), 4)

    def test_no_match(self):
        self.assertEqual(count_subarrays_with_sum([2, 4], 9), 0)


if __name__ == "__main__":
    unittest.main()
