# Given an array of strings strs, group the anagrams together
# You can return the answer in any order
# Anagram is a word or phrase formed by rearranging the letters of a different
# word or phrase, typically using all the original letters exactly once

from collections import defaultdict
import unittest


class Solution:
    def group_anagrams(self, strs: list[str]) -> list[list[str]]:
        # for each missing key an empty list will be automatically created
        res = defaultdict(list)
        for word in strs:
            key: tuple[str, ...] = tuple(sorted(word))
            res[key].append(word)
        return list(res.values())


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_group_anagrams(self) -> None:
        cases = [
            # (strs, expected)
            (
                ["eat", "tea", "tan", "ate", "nat", "bat"],
                [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
            ),  # LeetCode example 1
            ([""], [[""]]),  # LeetCode example 2: an empty string
            (["a"], [["a"]]),  # LeetCode example 3: a single letter
            (["act", "tac", "cat"], [["act", "tac", "cat"]]),  # one group
            (["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]]),  # no anagrams
            (["", ""], [["", ""]]),  # two empty strings
            (["ab", "ba", "ab"], [["ab", "ba", "ab"]]),  # the same word twice
            (
                ["aab", "aba", "abb", "bab"],
                [["aab", "aba"], ["abb", "bab"]],
            ),  # same letters, different counts
            (["a", "ab", "ba", "b"], [["a"], ["ab", "ba"], ["b"]]),  # different lengths
        ]
        for strs, expected in cases:
            with self.subTest(strs=strs):
                # the problem accepts the groups, and the words inside a group,
                # in any order
                result = self.solution.group_anagrams(strs)
                self.assertCountEqual(
                    [sorted(group) for group in result],
                    [sorted(group) for group in expected],
                )


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/49-medium-group-anagrams.py
"""
