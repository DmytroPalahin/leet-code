# Given an array of integers temperatures represents the daily temperatures,
# return an array answer such that answer[i] is the number of days you have to wait
# after the ith day to get a warmer temperature
# If there is no future day for which this is possible, keep answer[i] == 0 instead

import unittest
from typing import List


class Solution:
    def daily_temperatures(self, temperatures: List[int]) -> List[int]:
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
    def test_(self):
        solution = Solution()

        # test cases
        self.assertEqual(
            solution.daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0],
        )
        self.assertEqual(
            solution.daily_temperatures([30, 40, 50, 60]),
            [1, 1, 1, 0],
        )
        self.assertEqual(
            solution.daily_temperatures([30, 60, 90]),
            [1, 1, 0],
        )


if __name__ == "__main__":
    unittest.main()

# python 739-medium-daily-temperatures.py
