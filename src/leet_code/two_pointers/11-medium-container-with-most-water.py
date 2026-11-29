# You are given an integer array height of length n
# There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i])
# Find two lines that together with the x-axis form a container, such that the container contains the most water
# Return the maximum amount of water a container can store
# Notice that you may not slant the container

import unittest


class Solution:
    def max_area(self, height: list[int]) -> int:
        max_area = 0
        left = 0
        right: int = len(height) - 1
        while left < right:
            max_area: int = max(
                max_area, (right - left) * min(height[left], height[right])
            )
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_max_area(self) -> None:
        cases = [
            # (height, expected)
            ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),  # LeetCode example 1: 8 and 7, width 7
            ([1, 1], 1),  # LeetCode example 2: two lines
            ([0, 0], 0),  # no height at all
            ([0, 5], 0),  # one of two lines has no height
            ([3, 3, 3, 3], 9),  # equal lines: the widest container
            ([1, 2, 3, 4, 5], 6),  # increasing
            ([5, 4, 3, 2, 1], 6),  # decreasing
            ([4, 3, 2, 1, 4], 16),  # the two outer lines
            ([1, 2, 1], 2),  # the outer lines, limited by the lower one
            ([1, 1000, 1000, 1], 1000),  # two tall neighbours beat the wide pair
            ([2, 3, 4, 5, 18, 17, 6], 17),  # the answer is inside, not at the ends
        ]
        for height, expected in cases:
            with self.subTest(height=height):
                self.assertEqual(self.solution.max_area(height), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/two_pointers/11-medium-container-with-most-water.py
"""
