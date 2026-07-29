# Given an integer array nums, return true if any value appears at least
# twice in the array, and return false if every element is distinct

import unittest
from typing import List


class Solution:
    def contains_duplicate(self, nums: List[int]) -> bool:
        nums_set = set(nums)
        return len(nums) != len(nums_set)


class TestSolution(unittest.TestCase):
    def test_contains_duplicate(self):
        solution = Solution()

        # test cases
        self.assertTrue(solution.contains_duplicate([1, 2, 3, 1]))
        self.assertTrue(solution.contains_duplicate([1, 2, 3, 3]))
        self.assertFalse(solution.contains_duplicate([1, 2, 3, 4]))
        self.assertTrue(solution.contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))
        self.assertFalse(solution.contains_duplicate([]))
        self.assertFalse(solution.contains_duplicate([1]))


if __name__ == "__main__":
    unittest.main()

# python 217-easy-contains-duplicate.py
