# Given an array of integers temperatures represents the daily temperatures,
# return an array answer such that answer[i] is the number of days you have to wait
# after the ith day to get a warmer temperature
# If there is no future day for which this is possible, keep answer[i] == 0 instead

import unittest


class Solution:
    def daily_temperatures(self, temperatures: list[int]) -> list[int]:
        # monotonic stack
        res = [0] * len(temperatures)
        stack = []  # pair -> (temp, index)
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                res[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
            stack.append((temperatures[i], i))
        return res


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_daily_temperatures(self) -> None:
        cases = [
            # (temperatures, expected)
            (
                [73, 74, 75, 71, 69, 72, 76, 73],
                [1, 1, 4, 2, 1, 1, 0, 0],
            ),  # LeetCode example 1
            ([30, 40, 50, 60], [1, 1, 1, 0]),  # LeetCode example 2
            ([30, 60, 90], [1, 1, 0]),  # LeetCode example 3
            ([50], [0]),  # a single day
            ([], []),  # no days (outside the LeetCode constraints)
            ([90, 80, 70], [0, 0, 0]),  # only colder days ahead
            ([70, 70, 70], [0, 0, 0]),  # the same temperature is not warmer
            ([70, 70, 71], [2, 1, 0]),  # equal days wait for the same warmer day
            ([75, 71, 69, 72], [0, 2, 1, 0]),  # one warmer day answers two days
        ]
        for temperatures, expected in cases:
            with self.subTest(temperatures=temperatures):
                self.assertEqual(
                    self.solution.daily_temperatures(temperatures), expected
                )


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/stack/739-medium-daily-temperatures.py
"""
