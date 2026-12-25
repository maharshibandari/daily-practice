import unittest

from rotate_list import rotate_right


class RotateRightTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(rotate_right([], 3), [])

    def test_positive_rotation(self):
        self.assertEqual(rotate_right([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3])

    def test_rotation_larger_than_length(self):
        self.assertEqual(rotate_right([1, 2, 3], 4), [3, 1, 2])

    def test_full_rotation(self):
        self.assertEqual(rotate_right([1, 2, 3], 3), [1, 2, 3])

    def test_negative_steps_rotate_left(self):
        self.assertEqual(rotate_right([1, 2, 3, 4], -1), [2, 3, 4, 1])

    def test_input_is_not_modified(self):
        source = [1, 2, 3]
        self.assertEqual(rotate_right(source, 1), [3, 1, 2])
        self.assertEqual(source, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
