# Given an array of integers heights representing the histogram's bar height
# where the width of each bar is 1, return the area of the largest rectangle
# in the histogram

import unittest


class Solution:
    def largest_rectangle_area(self, heights: list[int]) -> int:
        max_area = 0
        # monotonic stack
        stack = []  # pair -> (index, height)
        for i, height in enumerate(heights):
            start_index = i
            while stack and height < stack[-1][1]:
                index_pop, height_pop = stack.pop()
                max_area = max(max_area, height_pop * (i - index_pop))
                start_index = index_pop
            stack.append((start_index, height))

        for i, height in stack:
            max_area = max(max_area, height * (len(heights) - i))
        return max_area


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_largest_rectangle_area(self) -> None:
        cases = [
            # (heights, expected)
            ([2, 1, 5, 6, 2, 3], 10),  # LeetCode example 1: 5 and 6, height 5
            ([2, 4], 4),  # LeetCode example 2
            ([5], 5),  # a single bar
            ([], 0),  # no bars (outside the LeetCode constraints)
            ([0], 0),  # a bar of height zero
            ([0, 0, 0], 0),  # only zeros
            ([2, 0, 2], 2),  # a zero splits the histogram
            ([1, 1, 1, 1, 1, 1, 1, 1], 8),  # equal bars: the whole width
            ([2, 2, 2], 6),  # equal bars stay on the stack until the end
            ([1, 2, 1], 3),  # the lowest bar spans everything
            ([2, 1, 2], 3),  # a lower bar extends back over the popped ones
            ([1, 2, 3, 4, 5], 9),  # increasing: found after the loop
            ([5, 4, 3, 2, 1], 9),  # decreasing: found while popping
            ([6, 2, 5, 4, 5, 1, 6], 12),  # 5, 4 and 5, height 4
            ([3, 6, 5, 7, 4, 8, 1, 0], 20),  # 6, 5, 7, 4 and 8, height 4
        ]
        for heights, expected in cases:
            with self.subTest(heights=heights):
                self.assertEqual(
                    self.solution.largest_rectangle_area(heights), expected
                )


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/stack/84-hard-largest-rectangle-in-histogram.py
"""
