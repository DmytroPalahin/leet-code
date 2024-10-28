# Given an array of integers heights representing the histogram's bar height
# where the width of each bar is 1, return the area of the largest rectangle
# in the histogram

import unittest
from typing import List


class Solution:
    def largest_rectangle_area(self, heights: List[int]) -> int:
        max_area = 0
        # monotonic stack
        stack = []  # pair -> (index, height)
        for i, height in enumerate(heights):
            start_index = i
            while stack and height < stack[-1][1]:
                index_pop, height_pop = stack.pop()
                max_area = max(max_area, height_pop * (i - index_pop))
                start_index = index_pop
            stack.append((start_index, heights[i]))

        for i, height in stack:
            max_area = max(max_area, height * (len(heights) - i))
        return max_area


class TestSolution(unittest.TestCase):
    def test_largest_rectangle_area(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.largest_rectangle_area([2, 1, 5, 6, 2, 3]), 10)
        self.assertEqual(solution.largest_rectangle_area([2, 4]), 4)
        self.assertEqual(solution.largest_rectangle_area([1, 2, 1]), 3)
        self.assertEqual(solution.largest_rectangle_area([2, 0, 2]), 2)
        self.assertEqual(solution.largest_rectangle_area([1, 1, 1, 1, 1, 1, 1, 1]), 8)
        self.assertEqual(solution.largest_rectangle_area([3, 6, 5, 7, 4, 8, 1, 0]), 20)


if __name__ == "__main__":
    unittest.main()

# python 84-hard-largest-rectangle-in-histogram.py
