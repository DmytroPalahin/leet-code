# Given an integer array nums, return true if any value appears at least
# twice in the array, and return false if every element is distinct

import unittest


class Solution:
    def contains_duplicate(self, nums: list[int]) -> bool:
        nums_set = set(nums)
        return len(nums) != len(nums_set)


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_contains_duplicate(self) -> None:
        cases = [
            # (nums, expected)
            ([1, 2, 3, 1], True),  # LeetCode example 1: first and last
            ([1, 2, 3, 4], False),  # LeetCode example 2
            ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),  # LeetCode example 3
            ([1, 2, 3, 3], True),  # neighbours at the end
            ([2, 2], True),  # only the duplicate
            ([], False),  # empty list
            ([1], False),  # a single number
            ([-1, 1], False),  # same digits, different sign
            ([-7, 0, 3, -7], True),  # a negative duplicate
            ([0, 0], True),  # zero twice
        ]
        for nums, expected in cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.contains_duplicate(nums), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/217-easy-contains-duplicate.py
"""
