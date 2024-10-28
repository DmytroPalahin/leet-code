# Given an array of strings strs, group the anagrams together
# You can return the answer in any order
# Anagram is a word or phrase formed by rearranging the letters of a different
# word or phrase, typically using all the original letters exactly once

import unittest
from collections import defaultdict
from typing import List


class Solution:
    def group_anagrams(self, strs: List[str]) -> List[List[str]]:
        # for each missing key an empty list will be automatically created
        res = defaultdict(list)
        for word in strs:
            key = tuple(sorted(word))
            res[key].append(word)
        return list(res.values())


class TestSolution(unittest.TestCase):
    def test_group_anagrams(self):
        solution = Solution()

        # test cases
        self.assertEqual(
            solution.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
            [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
        )
        self.assertEqual(solution.group_anagrams([""]), [[""]])
        self.assertEqual(solution.group_anagrams(["a"]), [["a"]])
        self.assertEqual(
            solution.group_anagrams(["act", "tac", "cat"]), [["act", "tac", "cat"]]
        )


if __name__ == "__main__":
    unittest.main()

# python 49-medium-group-anagrams.py
