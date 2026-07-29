# Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order,
# find two numbers such that they add up to a specific target number
# Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length
# Return the indices of the two numbers, index1 and index2, added by one as an integer array [index1, index2] of length 2
# The tests are generated such that there is exactly one solution
# You may not use the same element twice
# Your solution must use only constant extra space

import unittest
from typing import List


class Solution:
    def two_sum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            cur_sum = numbers[left] + numbers[right]
            if cur_sum > target:
                right -= 1
            elif cur_sum < target:
                left += 1
            else:
                return [left + 1, right + 1]
        raise ValueError("The pair must be found")


class TestSolution(unittest.TestCase):
    def test_two_sum(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.two_sum([2, 7, 11, 15], 9), [1, 2])
        self.assertEqual(solution.two_sum([2, 3, 4], 6), [1, 3])
        self.assertEqual(solution.two_sum([-1, 0], -1), [1, 2])


if __name__ == "__main__":
    unittest.main()

# python 167-medium-two-sum-II-input-array-is-sorted.py
