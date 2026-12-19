import unittest

from first_unique_index import first_unique_index


class FirstUniqueIndexTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(first_unique_index(""), -1)

    def test_single_character(self):
        self.assertEqual(first_unique_index("x"), 0)

    def test_returns_earliest_unique_character(self):
        self.assertEqual(first_unique_index("swiss"), 1)

    def test_no_unique_character(self):
        self.assertEqual(first_unique_index("aabb"), -1)

    def test_uses_python_string_indices_for_unicode(self):
        self.assertEqual(first_unique_index("😀a😀b"), 1)


if __name__ == "__main__":
    unittest.main()
