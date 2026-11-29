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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_two_sum(self) -> None:
        cases = [
            # (nums, target, expected)
            ([2, 7, 11, 15], 9, [0, 1]),  # LeetCode example 1
            ([3, 2, 4], 6, [1, 2]),  # LeetCode example 2: 3 cannot be used twice
            ([3, 3], 6, [0, 1]),  # LeetCode example 3: equal numbers
            ([-3, 4, 3, 90], 0, [0, 2]),  # a negative number
            ([-1, -2, -3, -4, -5], -8, [2, 4]),  # only negative numbers
            ([0, 4, 3, 0], 0, [0, 3]),  # zeros
            ([1, 2, 3, 4, 5], 9, [3, 4]),  # the pair is at the end
        ]
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                # the problem accepts the two indices in any order
                self.assertCountEqual(self.solution.two_sum(nums, target), expected)

    def test_two_sum_without_solution(self) -> None:
        cases = [
            # (nums, target)
            ([1, 2], 10),  # no pair adds up to the target
            ([5], 5),  # a single number is not a pair
            ([], 0),  # empty list
        ]
        for nums, target in cases:
            with self.subTest(nums=nums, target=target), self.assertRaises(ValueError):
                self.solution.two_sum(nums, target)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/1-easy-two-sum.py
"""
