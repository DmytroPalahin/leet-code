# Given an integer array nums, return all the triplets
# [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k,
# and nums[i] + nums[j] + nums[k] == 0
# Notice that the solution set must not contain duplicate triplets

import unittest


class Solution:
    def three_sum(self, nums: list[int]) -> list[list[int]]:
        sorted_nums: list[int] = sorted(nums)
        res: list[list[int]] = []
        for i in range(len(sorted_nums) - 2):
            # to avoid triplets with duplicates and permutations
            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue
            left: int = i + 1
            right: int = len(sorted_nums) - 1
            while left < right:
                cur_sum: int = sorted_nums[i] + sorted_nums[left] + sorted_nums[right]
                if cur_sum > 0:
                    right -= 1
                elif cur_sum < 0:
                    left += 1
                else:
                    res.append([sorted_nums[i], sorted_nums[left], sorted_nums[right]])
                    left += 1
                    while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                        left += 1
        return res


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_three_sum(self) -> None:
        cases = [
            # (nums, expected), every expected triplet is written in ascending order
            ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),  # LeetCode example 1
            ([0, 1, 1], []),  # LeetCode example 2: no triplet
            ([0, 0, 0], [[0, 0, 0]]),  # LeetCode example 3: only zeros
            ([], []),  # empty list
            ([1, -1], []),  # fewer than three numbers
            ([1, 2, 3], []),  # only positive numbers
            ([-1, -2, -3], []),  # only negative numbers
            ([0, 0, 0, 0, 1], [[0, 0, 0]]),  # the same triplet is reported once
            ([1, -1, -1, 0], [[-1, 0, 1]]),  # a duplicate of the first number
            ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]]),  # two triplets, one start
            ([-2, -2, 4, 4], [[-2, -2, 4]]),  # duplicates on both sides
            ([-1, -1, -1, 2, 2], [[-1, -1, 2]]),  # three equal starts
            ([3, 0, -2, -1, 1, 2], [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]),  # unsorted
        ]
        for nums, expected in cases:
            with self.subTest(nums=nums):
                # the problem accepts the triplets, and the numbers inside
                # a triplet, in any order
                result = self.solution.three_sum(nums)
                self.assertCountEqual([sorted(triplet) for triplet in result], expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/two_pointers/15-medium-3sum.py
"""
