# Given an integer array nums, return an array answer such that answer[i]
# is equal to the product of all the elements of nums except nums[i]
# The product of any prefix or suffix of nums is guaranteed
# to fit in a 32-bit integer
# You must write an algorithm that runs in O(n) time and without
# using the division operation

import unittest


class Solution:
    def product_except_self(self, nums: list[int]) -> list[int]:
        # create an array that stores the product of all the elements to the left of each index
        # create a second pass to store the product of all the elements to the right of each index
        # multiply the left and right products
        left_product: list[int] = [1] * len(nums)
        right_product: list[int] = [1] * len(nums)

        p = 1
        i = 1
        while i < len(nums):
            p *= nums[i - 1]
            left_product[i] *= p
            i += 1

        p = 1
        i: int = len(nums) - 2
        while i >= 0:
            p *= nums[i + 1]
            right_product[i] *= p
            i -= 1

        res: list[int] = []
        i = 0
        while i < len(nums):
            res.append(left_product[i] * right_product[i])
            i += 1
        return res


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_product_except_self(self) -> None:
        cases = [
            # (nums, expected)
            ([1, 2, 3, 4], [24, 12, 8, 6]),  # LeetCode example 1
            ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),  # LeetCode example 2: one zero
            ([2, 3], [3, 2]),  # two numbers: each gets the other
            ([1, 1, 1, 1], [1, 1, 1, 1]),  # only ones
            ([-1, -2, -3], [6, 3, 2]),  # only negative numbers
            ([2, -3, 4], [-12, 8, -6]),  # mixed signs
            ([0, 4, 5], [20, 0, 0]),  # zero at the start
            ([4, 5, 0], [0, 0, 20]),  # zero at the end
            ([0, 0, 2], [0, 0, 0]),  # two zeros: every product is zero
        ]
        for nums, expected in cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.product_except_self(nums), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/238-medium-product-of-array-except-self.py
"""
