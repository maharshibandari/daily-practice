import unittest

from next_greater import next_greater_values


class NextGreaterValuesTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(next_greater_values([]), [])

    def test_increasing_values_resolve_every_position(self):
        self.assertEqual(next_greater_values([1, 2, 3]), [2, 3, None])

    def test_decreasing_values_have_no_greater_successors(self):
        self.assertEqual(next_greater_values([4, 3, 2]), [None, None, None])

    def test_equal_values_do_not_count_as_greater(self):
        self.assertEqual(next_greater_values([2, 2, 3]), [3, 3, None])

    def test_mixed_values(self):
        self.assertEqual(next_greater_values([2, 1, 4, 3]), [4, 4, None, None])


if __name__ == "__main__":
    unittest.main()
