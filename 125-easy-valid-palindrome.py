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
    def test_is_palindrome(self):
        solution = Solution()

        # test cases
        self.assertTrue(solution.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(solution.is_palindrome("race a car"))
        self.assertTrue(solution.is_palindrome(" "))


if __name__ == "__main__":
    unittest.main()

# python 125-easy-valid-palindrome.py
