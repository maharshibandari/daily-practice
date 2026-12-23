import unittest

from longest_common_prefix import longest_common_prefix


class LongestCommonPrefixTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(longest_common_prefix([]), "")

    def test_single_word(self):
        self.assertEqual(longest_common_prefix(["practice"]), "practice")

    def test_shared_prefix(self):
        self.assertEqual(longest_common_prefix(["flower", "flow", "flight"]), "fl")

    def test_no_shared_prefix(self):
        self.assertEqual(longest_common_prefix(["dog", "racecar"]), "")

    def test_one_word_is_a_prefix_of_another(self):
        self.assertEqual(longest_common_prefix(["inter", "internet"]), "inter")

    def test_unicode_prefix(self):
        self.assertEqual(longest_common_prefix(["café-au-lait", "café noir"]), "café")

    def test_duplicate_words(self):
        self.assertEqual(longest_common_prefix(["same", "same"]), "same")


if __name__ == "__main__":
    unittest.main()
