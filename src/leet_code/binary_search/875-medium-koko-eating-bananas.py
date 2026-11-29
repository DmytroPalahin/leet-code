# Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours
# Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile
# If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour
# Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return
# Return the minimum integer k such that she can eat all the bananas within h hours

import math
import unittest
from xmlrpc.client import boolean

# class Solution:
#     def min_eating_speed(self, piles: list[int], h: int) -> int:
#         if len(piles) > h:
#             return -1  # not enough hours to eat all piles
#         elif len(piles) == h:
#             return max(piles)  # each pile must be eaten in one hour
#         elif sum(piles) <= h:
#             return 1  # can eat one banana per hour
#         else:
#             for k in range(1, max(piles) + 1):
#                 total_hours_per_k_speed = sum([math.ceil(pile / k) for pile in piles])
#                 if total_hours_per_k_speed <= h:
#                     return k
#             raise ValueError("No valid eating speed found")


class Solution:
    def min_eating_speed(self, piles: list[int], h: int) -> int:
        # range of possible answers: left = 1 & right = max(piles)
        # for each average speed we ask will Koko finish in h hours?
        left = 1
        right = max(piles)

        def speed_passed(curr_speed: int, h: int) -> boolean:
            total_hours_per_k_speed = sum(
                [math.ceil(pile / curr_speed) for pile in piles]
            )
            return total_hours_per_k_speed <= h

        while left < right:
            middle = (left + right) // 2
            if speed_passed(curr_speed=middle, h=h):
                right = middle
            else:
                left = middle + 1

        return left


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_min_eating_speed(self) -> None:
        cases = [
            # (piles, h, expected)
            ([3, 6, 7, 11], 8, 4),  # LeetCode example 1
            ([30, 11, 23, 4, 20], 5, 30),  # LeetCode example 2: one hour per pile
            ([30, 11, 23, 4, 20], 6, 23),  # LeetCode example 3: one spare hour
            ([1, 4, 3, 2], 9, 2),  # speed 1 needs ten hours
            ([25, 10, 23, 4], 4, 25),  # one hour per pile: the largest pile
            ([10, 10, 10], 3, 10),  # equal piles, one hour each
            ([10, 10, 10], 1000, 1),  # more hours than bananas
            ([1, 1, 1], 3, 1),  # the lowest possible speed
            ([5], 5, 1),  # a single pile, one banana per hour
            ([5], 2, 3),  # a single pile, rounded up
            ([5], 1, 5),  # a single pile, one hour
            ([2, 2], 3, 2),  # the spare hour is not enough to slow down
            ([1, 1, 1, 999999999], 10, 142857143),  # a huge pile
            ([312884470], 312884469, 2),  # one hour short of speed 1
            ([1000000000], 2, 500000000),  # the largest pile allowed
        ]
        for piles, h, expected in cases:
            with self.subTest(piles=piles, h=h):
                self.assertEqual(self.solution.min_eating_speed(piles, h), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/binary_search/875-medium-koko-eating-bananas.py
"""
