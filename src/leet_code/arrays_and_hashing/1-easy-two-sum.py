# Given an array of integers nums and an integer target,
# return indices of the two numbers such that they add up to target
# You may assume that each input would have exactly one solution,
# and you may not use the same element twice
# You can return the answer in any order

import unittest


class Solution:
    def two_sum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        raise ValueError("No solution found")


class TestSolution(unittest.TestCase):
    def test_two_sum(self) -> None:
        solution = Solution()

        # test cases
        self.assertEqual(solution.two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(solution.two_sum([3, 2, 4], 6), [1, 2])
        self.assertEqual(solution.two_sum([3, 3], 6), [0, 1])


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/1-easy-two-sum.py
"""
