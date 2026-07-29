# There are n cars at given miles away from the starting mile 0, traveling to reach the mile target
# You are given two integer array position and speed, both of length n, where position[i]
# is the starting mile of the ith car and speed[i] is the speed of the ith car in miles per hour
# A car cannot pass another car, but it can catch up and then travel next to it at the speed of the slower car
# A car fleet is a car or cars driving next to each other
# The speed of the car fleet is the minimum speed of any car in the fleet
# If a car catches up to a car fleet at the mile target, it will still be considered as part of the car fleet
# Return the number of car fleets that will arrive at the destination

import unittest
from typing import List


class Solution:
    def car_fleet(self, target: int, position: List[int], speed: List[int]) -> int:
        nb_fleets = 0
        time = []
        pos_speed = []

        for i in range(len(position)):
            pos_speed.append((position[i], speed[i]))

        pos_speed.sort(key=lambda x: x[0])

        for i in range(len(pos_speed)):
            time.append((target - pos_speed[i][0]) / pos_speed[i][1])

        i = len(time) - 1
        while i >= 0:
            j = i - 1
            while time[i] >= time[j] and j >= 0:
                j -= 1
            i = j
            nb_fleets += 1
        return nb_fleets


class TestSolution(unittest.TestCase):
    def test_car_fleet(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)
        self.assertEqual(solution.car_fleet(10, [3], [3]), 1)
        self.assertEqual(solution.car_fleet(100, [0, 2, 4], [4, 2, 1]), 1)


if __name__ == "__main__":
    unittest.main()

# python 853-medium-car-fleet.py
