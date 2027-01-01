import unittest

from merge_lists import merge_sorted_lists


class MergeSortedListsTests(unittest.TestCase):
    def test_both_empty(self):
        self.assertEqual(merge_sorted_lists([], []), [])

    def test_one_empty(self):
        self.assertEqual(merge_sorted_lists([], [1, 2]), [1, 2])
        self.assertEqual(merge_sorted_lists([3], []), [3])

    def test_interleaved(self):
        self.assertEqual(merge_sorted_lists([1, 4, 8], [2, 3, 9]), [1, 2, 3, 4, 8, 9])

    def test_duplicates_are_preserved(self):
        self.assertEqual(merge_sorted_lists([1, 2, 2], [2, 3]), [1, 2, 2, 2, 3])

    def test_negative_values(self):
        self.assertEqual(merge_sorted_lists([-5, -1], [-3, 0]), [-5, -3, -1, 0])

    def test_inputs_are_not_modified(self):
        left, right = [1, 3], [2, 4]
        merge_sorted_lists(left, right)
        self.assertEqual(left, [1, 3])
        self.assertEqual(right, [2, 4])


if __name__ == "__main__":
    unittest.main()
