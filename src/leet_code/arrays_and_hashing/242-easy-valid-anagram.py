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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_is_anagram(self) -> None:
        cases = [
            # (s, t, expected)
            ("anagram", "nagaram", True),  # LeetCode example 1
            ("hello", "ehlol", True),
            ("abc", "abc", True),  # identical strings
            ("a", "a", True),  # single character
            ("", "", True),  # empty strings
            ("日本", "本日", True),  # non-ASCII characters (LeetCode follow-up)
            ("rat", "cat", False),  # same length, different letters
            ("aab", "abb", False),  # same letters, different counts
            ("ab", "abc", False),  # different lengths
        ]
        for s, t, expected in cases:
            with self.subTest(s=s, t=t):
                self.assertEqual(self.solution.is_anagram(s, t), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/242-easy-valid-anagram.py
"""
