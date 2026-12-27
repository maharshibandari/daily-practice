import unittest

from insertion_index import insertion_index


class InsertionIndexTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(insertion_index([], 4), 0)

    def test_before_first_and_after_last(self):
        values = [2, 4, 6]
        self.assertEqual(insertion_index(values, 1), 0)
        self.assertEqual(insertion_index(values, 7), 3)

    def test_insertion_between_values(self):
        self.assertEqual(insertion_index([2, 4, 6], 5), 2)

    def test_returns_leftmost_duplicate_position(self):
        self.assertEqual(insertion_index([1, 3, 3, 3, 8], 3), 1)

    def test_does_not_modify_input(self):
        values = [1, 2, 4]
        self.assertEqual(insertion_index(values, 3), 2)
        self.assertEqual(values, [1, 2, 4])


if __name__ == "__main__":
    unittest.main()
