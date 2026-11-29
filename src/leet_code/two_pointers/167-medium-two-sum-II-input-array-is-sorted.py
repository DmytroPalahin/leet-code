# Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order,
# find two numbers such that they add up to a specific target number
# Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length
# Return the indices of the two numbers, index1 and index2, added by one as an integer array [index1, index2] of length 2
# The tests are generated such that there is exactly one solution
# You may not use the same element twice
# Your solution must use only constant extra space

import unittest


class Solution:
    def two_sum(self, numbers: list[int], target: int) -> list[int]:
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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_two_sum(self) -> None:
        cases = [
            # (numbers, target, expected), the indices start at 1
            ([2, 7, 11, 15], 9, [1, 2]),  # LeetCode example 1
            ([2, 3, 4], 6, [1, 3]),  # LeetCode example 2: first and last
            ([-1, 0], -1, [1, 2]),  # LeetCode example 3: two numbers
            ([1, 2, 3, 4, 5], 3, [1, 2]),  # the pair is at the start
            ([1, 2, 3, 4, 5], 9, [4, 5]),  # the pair is at the end
            ([1, 3, 3, 7], 6, [2, 3]),  # equal neighbours in the middle
            ([0, 0, 3, 4], 0, [1, 2]),  # zeros
            ([-5, -3, 0, 2, 8], -8, [1, 2]),  # negative target
            ([-3, -1, 2, 5, 9], 8, [2, 5]),  # only the left pointer moves
        ]
        for numbers, target, expected in cases:
            with self.subTest(numbers=numbers, target=target):
                self.assertEqual(self.solution.two_sum(numbers, target), expected)

    def test_two_sum_without_solution(self) -> None:
        cases = [
            # (numbers, target)
            ([1, 2, 3], 10),  # no pair adds up to the target
            ([4], 4),  # a single number is not a pair
            ([], 0),  # empty list
        ]
        for numbers, target in cases:
            with (
                self.subTest(numbers=numbers, target=target),
                self.assertRaises(ValueError),
            ):
                self.solution.two_sum(numbers, target)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/two_pointers/167-medium-two-sum-II-input-array-is-sorted.py
"""
