import unittest

from longest_run import longest_run_of_ones


class LongestRunOfOnesTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(longest_run_of_ones([]), 0)

    def test_all_ones(self):
        self.assertEqual(longest_run_of_ones([1, 1, 1, 1]), 4)

    def test_no_ones(self):
        self.assertEqual(longest_run_of_ones([0, 0]), 0)

    def test_maximum_run_in_middle(self):
        self.assertEqual(longest_run_of_ones([1, 0, 1, 1, 1, 0, 1]), 3)

    def test_accepts_one_pass_iterable(self):
        self.assertEqual(longest_run_of_ones(iter([0, 1, 1, 0])), 2)

    def test_rejects_non_binary_value(self):
        with self.assertRaises(ValueError):
            longest_run_of_ones([1, 2, 1])


if __name__ == "__main__":
    unittest.main()
