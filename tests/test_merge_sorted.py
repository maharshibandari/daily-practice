import unittest

from merge_sorted import merge_sorted


class MergeSortedTests(unittest.TestCase):
    def test_both_empty(self):
        self.assertEqual(merge_sorted([], []), [])

    def test_one_side_empty(self):
        self.assertEqual(merge_sorted([], [1, 3]), [1, 3])
        self.assertEqual(merge_sorted([2, 4], []), [2, 4])

    def test_interleaved_values(self):
        self.assertEqual(merge_sorted([1, 4, 7], [2, 3, 8]), [1, 2, 3, 4, 7, 8])

    def test_duplicates_are_kept(self):
        self.assertEqual(merge_sorted([1, 2, 2], [2, 2, 3]), [1, 2, 2, 2, 2, 3])

    def test_all_values_on_one_side(self):
        self.assertEqual(merge_sorted([1, 2], [5, 6]), [1, 2, 5, 6])

    def test_returns_a_new_list(self):
        source = [1, 2]
        result = merge_sorted(source, [3])
        self.assertEqual(result, [1, 2, 3])
        self.assertIsNot(result, source)


if __name__ == "__main__":
    unittest.main()
