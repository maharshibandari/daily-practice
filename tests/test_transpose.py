import unittest

from transpose import transpose


class TransposeTests(unittest.TestCase):
    def test_empty_matrix(self):
        self.assertEqual(transpose([]), [])

    def test_matrix_with_empty_rows(self):
        self.assertEqual(transpose([[], []]), [])

    def test_rectangular_matrix(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])

    def test_single_row(self):
        self.assertEqual(transpose([[7, 8]]), [[7], [8]])

    def test_single_column(self):
        self.assertEqual(transpose([[7], [8]]), [[7, 8]])

    def test_rejects_ragged_matrix(self):
        with self.assertRaises(ValueError):
            transpose([[1, 2], [3]])

    def test_does_not_modify_input(self):
        matrix = [[1, 2], [3, 4]]
        self.assertEqual(transpose(matrix), [[1, 3], [2, 4]])
        self.assertEqual(matrix, [[1, 2], [3, 4]])


if __name__ == "__main__":
    unittest.main()
