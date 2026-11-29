# Given n non-negative integers representing an elevation map where the width
# of each bar is 1, compute how much water it can trap after raining

import unittest


class Solution:
    # without two pointers have Time Limit Exceeded
    def trap_aux(self, height: list[int]) -> int:
        # water height at i-th position: min(max_left_h, max_right_h) - height[i]
        max_left_height: list[int] = [
            max(height[:i]) if i > 0 else 0 for i in range(len(height))
        ]
        max_right_height: list[int] = [
            max(height[i + 1 :]) if i + 1 < len(height) else 0
            for i in range(len(height))
        ]
        min_max_left_right: list[int] = [
            min(max_left_height[i], max_right_height[i]) for i in range(len(height))
        ]
        water_trapped: list[int] = []
        for i in range(len(height)):
            diff: int = min_max_left_right[i] - height[i]
            if diff > 0:
                water_trapped.append(diff)
            else:
                water_trapped.append(0)

        return sum(water_trapped)

    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = height[left], height[right]
        water_trapped = 0
        while left < right:
            if max_left <= max_right:
                left += 1
                water_trapped += max(0, min(max_left, max_right) - height[left])
                max_left = max(max_left, height[left])
            else:
                right -= 1
                water_trapped += max(0, min(max_left, max_right) - height[right])
                max_right = max(max_right, height[right])
        return water_trapped


class TestSolution(unittest.TestCase):
    def test_trap_aux(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.trap_aux([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(solution.trap_aux([4, 2, 0, 3, 2, 5]), 9)

    def test_trap(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(solution.trap([4, 2, 0, 3, 2, 5]), 9)


if __name__ == "__main__":
    unittest.main()

# python 42-hard-trapping-rain-water.py
