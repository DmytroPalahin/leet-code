# Given an array of integers nums which is sorted in ascending order,
# and an integer target, write a function to search target in nums
# If target exists, then return its index. Otherwise, return -1
# You must write an algorithm with O(log n) runtime complexity

import unittest
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1


class TestSolution(unittest.TestCase):
    def test_search(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 2), -1)
        self.assertEqual(solution.search([5], 5), 0)


if __name__ == "__main__":
    unittest.main()

# python 704-easy-binary-search.py
