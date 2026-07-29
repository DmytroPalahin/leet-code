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
    def test_min_eating_speed(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.min_eating_speed([1, 4, 3, 2], 9), 2)
        self.assertEqual(solution.min_eating_speed([25, 10, 23, 4], 4), 25)
        self.assertEqual(solution.min_eating_speed([3, 6, 7, 11], 8), 4)
        self.assertEqual(solution.min_eating_speed([30, 11, 23, 4, 20], 5), 30)
        self.assertEqual(solution.min_eating_speed([30, 11, 23, 4, 20], 6), 23)
        self.assertEqual(solution.min_eating_speed([1, 1, 1, 999999999], 10), 142857143)


if __name__ == "__main__":
    unittest.main()

"""
uv run python src/leet_code/binary_search/875-medium-koko-eating-bananas.py
"""
