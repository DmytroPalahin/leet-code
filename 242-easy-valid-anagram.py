# Given two strings s and t, return true if t is an anagram of s,
# and false otherwise
# An Anagram is a word or phrase formed by rearranging the letters of a
# different word or phrase, typically using all the original letters
# exactly once

import unittest


class Solution:
    def is_anagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}
        for c in s:
            count_s[c] = count_s.get(c, 0) + 1
        for c in t:
            count_t[c] = count_t.get(c, 0) + 1

        # checks whether the dictionaries have the same keys and
        # corresponding values, regardless of the order of the keys
        return count_s == count_t


class TestSolution(unittest.TestCase):
    def test_is_anagram(self):
        solution = Solution()

        # test cases
        self.assertTrue(solution.is_anagram("anagram", "nagaram"))
        self.assertFalse(solution.is_anagram("rat", "cat"))
        self.assertTrue(solution.is_anagram("hello", "ehlol"))


if __name__ == "__main__":
    unittest.main()

# python 242-easy-valid-anagram.py
