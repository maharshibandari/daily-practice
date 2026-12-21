import unittest

from balanced_brackets import has_balanced_brackets


class BalancedBracketsTests(unittest.TestCase):
    def test_empty_and_unrelated_text(self):
        self.assertTrue(has_balanced_brackets(""))
        self.assertTrue(has_balanced_brackets("letters and 123"))

    def test_balanced_and_nested(self):
        self.assertTrue(has_balanced_brackets("([]{})"))
        self.assertTrue(has_balanced_brackets("call([value], {key: (1)})"))

    def test_unmatched_closer(self):
        self.assertFalse(has_balanced_brackets("]"))

    def test_unmatched_opener(self):
        self.assertFalse(has_balanced_brackets("text({"))

    def test_wrong_order(self):
        self.assertFalse(has_balanced_brackets("([)]"))

    def test_types_must_match(self):
        self.assertFalse(has_balanced_brackets("(]"))


if __name__ == "__main__":
    unittest.main()
