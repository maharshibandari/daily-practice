import unittest

from palindrome import is_palindrome


class IsPalindromeTests(unittest.TestCase):
    def test_empty_and_single_character(self):
        self.assertTrue(is_palindrome(""))
        self.assertTrue(is_palindrome("x"))

    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("level"))

    def test_case_and_punctuation_are_ignored(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama!"))

    def test_non_palindrome(self):
        self.assertFalse(is_palindrome("daily practice"))

    def test_unicode_casefold(self):
        self.assertTrue(is_palindrome("ßs"))

    def test_punctuation_only(self):
        self.assertTrue(is_palindrome(".,!?"))


if __name__ == "__main__":
    unittest.main()
