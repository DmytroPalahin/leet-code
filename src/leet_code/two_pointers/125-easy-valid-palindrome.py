# A phrase is a palindrome if, after converting all uppercase letters into lowercase
# letters and removing all non-alphanumeric characters,
# it reads the same forward and backward
# Alphanumeric characters include letters and numbers
# Given a string s, return true if it is a palindrome, or false otherwise

import unittest


class Solution:
    def is_palindrome(self, s: str) -> bool:
        alphanum = ""
        for c in s:
            if c.isalpha() or c.isdigit():
                alphanum += c.lower()
        return alphanum == alphanum[::-1]


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_is_palindrome(self) -> None:
        cases = [
            # (s, expected)
            ("A man, a plan, a canal: Panama", True),  # LeetCode example 1
            ("race a car", False),  # LeetCode example 2
            (" ", True),  # LeetCode example 3: nothing left after cleaning
            ("", True),  # empty string
            (".,!?", True),  # only punctuation
            ("a", True),  # a single letter
            ("aa", True),  # even length
            ("ab", False),  # two different letters
            ("Aa", True),  # letter case is ignored
            ("12321", True),  # digits count
            ("1a2", False),  # digits are compared too
            ("0P", False),  # a digit against a letter
            ("ab_a", True),  # an underscore is not alphanumeric
            ("No 'x' in Nixon", True),  # quotes and spaces
            ("Was it a car or a cat I saw?", True),  # a long phrase
        ]
        for s, expected in cases:
            with self.subTest(s=s):
                self.assertEqual(self.solution.is_palindrome(s), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/two_pointers/125-easy-valid-palindrome.py
"""
