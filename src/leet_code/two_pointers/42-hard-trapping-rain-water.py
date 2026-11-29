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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_trap(self) -> None:
        cases = [
            # (height, expected)
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),  # LeetCode example 1
            ([4, 2, 0, 3, 2, 5], 9),  # LeetCode example 2
            ([5], 0),  # a single bar
            ([3, 3], 0),  # two bars: nothing between them
            ([0, 0, 0], 0),  # no bars at all
            ([1, 2, 3, 4], 0),  # increasing: the water runs off to the left
            ([4, 3, 2, 1], 0),  # decreasing: the water runs off to the right
            ([2, 0, 2], 2),  # one hole
            ([3, 0, 0, 3], 6),  # a wide hole
            ([5, 0, 1], 1),  # limited by the lower right wall
            ([1, 0, 5], 1),  # limited by the lower left wall
            ([2, 1, 0, 1, 2], 4),  # a valley
            ([3, 1, 2, 1, 3], 5),  # a bump inside the pool
            ([4, 1, 3, 1, 5], 7),  # walls of different height
            ([5, 2, 1, 2, 1, 5], 14),  # a deep pool with an uneven floor
        ]
        # both implementations must give the same answers
        for method in (self.solution.trap, self.solution.trap_aux):
            for height, expected in cases:
                with self.subTest(method=method.__name__, height=height):
                    self.assertEqual(method(height), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/two_pointers/42-hard-trapping-rain-water.py
"""
