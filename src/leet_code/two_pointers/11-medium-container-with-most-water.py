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
    def test_max_area(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(solution.max_area([1, 1]), 1)


if __name__ == "__main__":
    unittest.main()

# python 11-medium-container-with-most-water.py
