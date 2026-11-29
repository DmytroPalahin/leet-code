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
    def test_three_sum(self):
        solution = Solution()

        # test cases
        self.assertCountEqual(
            solution.three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]]
        )
        self.assertCountEqual(solution.three_sum([0, 1, 1]), [])
        self.assertCountEqual(solution.three_sum([0, 0, 0]), [[0, 0, 0]])
        self.assertCountEqual(solution.three_sum([0, 0, 0, 0, 1]), [[0, 0, 0]])
        self.assertCountEqual(solution.three_sum([1, -1, -1, 0]), [[-1, 0, 1]])
        self.assertCountEqual(
            solution.three_sum([-2, 0, 1, 1, 2]), [[-2, 0, 2], [-2, 1, 1]]
        )


if __name__ == "__main__":
    unittest.main()

# python 15-medium-3sum.py
