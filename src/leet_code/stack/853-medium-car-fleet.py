# There are n cars at given miles away from the starting mile 0, traveling to reach the mile target
# You are given two integer array position and speed, both of length n, where position[i]
# is the starting mile of the ith car and speed[i] is the speed of the ith car in miles per hour
# A car cannot pass another car, but it can catch up and then travel next to it at the speed of the slower car
# A car fleet is a car or cars driving next to each other
# The speed of the car fleet is the minimum speed of any car in the fleet
# If a car catches up to a car fleet at the mile target, it will still be considered as part of the car fleet
# Return the number of car fleets that will arrive at the destination

import unittest


class Solution:
    def car_fleet(self, target: int, position: list[int], speed: list[int]) -> int:
        nb_fleets = 0
        pos_speed: list[tuple[int, int]] = sorted(zip(position, speed, strict=True))
        time: list[float] = [(target - pos) / spd for pos, spd in pos_speed]

        i: int = len(time) - 1
        while i >= 0:
            j: int = i - 1
            while j >= 0 and time[i] >= time[j]:
                j -= 1
            i: int = j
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
