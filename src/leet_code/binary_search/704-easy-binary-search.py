# Given an array of integers nums which is sorted in ascending order,
# and an integer target, write a function to search target in nums
# If target exists, then return its index. Otherwise, return -1
# You must write an algorithm with O(log n) runtime complexity

import unittest


class Solution:
    def search(self, nums: list[int], target: int) -> int:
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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_search(self) -> None:
        cases = [
            # (nums, target, expected)
            ([-1, 0, 3, 5, 9, 12], 9, 4),  # LeetCode example 1
            ([-1, 0, 3, 5, 9, 12], 2, -1),  # LeetCode example 2: between two values
            ([-1, 0, 3, 5, 9, 12], -1, 0),  # the first element
            ([-1, 0, 3, 5, 9, 12], 12, 5),  # the last element
            ([-1, 0, 3, 5, 9, 12], -5, -1),  # smaller than everything
            ([-1, 0, 3, 5, 9, 12], 20, -1),  # larger than everything
            ([5], 5, 0),  # a single element, found
            ([5], 3, -1),  # a single element, the target is smaller
            ([5], 8, -1),  # a single element, the target is larger
            ([1, 3], 1, 0),  # two elements, the left one
            ([1, 3], 3, 1),  # two elements, the right one
            ([1, 3], 2, -1),  # two elements, between them
            ([], 1, -1),  # empty list (outside the LeetCode constraints)
        ]
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_search_finds_every_element(self) -> None:
        # an odd and an even length take different paths through the halving
        for nums in ([-7, -3, 0, 2, 4, 9, 15], [-7, -3, 0, 2, 4, 9]):
            for index, target in enumerate(nums):
                with self.subTest(nums=nums, target=target):
                    self.assertEqual(self.solution.search(nums, target), index)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/binary_search/704-easy-binary-search.py
"""
