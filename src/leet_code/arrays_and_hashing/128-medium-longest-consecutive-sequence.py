# Given an unsorted array of integers nums, return the length
# of the longest consecutive elements sequence
# You must write an algorithm that runs in O(n) time

import unittest
from typing import List


class Solution:
    def longest_consecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        seq = []
        sub_seq = []
        for element in nums_set:
            if (element - 1) not in nums_set:
                # so element is the start of consecutive sub-sequence
                sub_seq.append(element)
                next_element = element + 1
                while next_element in nums_set:
                    sub_seq.append(next_element)
                    next_element += 1
                seq.append(sub_seq)
                sub_seq = []
        # get the length of the longest consecutive sub-sequence
        max_length = 0
        for sub_seq in seq:
            if len(sub_seq) > max_length:
                max_length = len(sub_seq)
        return max_length


class TestSolution(unittest.TestCase):
    def test_is_anagram(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(
            solution.longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9
        )
        self.assertEqual(solution.longest_consecutive([3, 2, 2, 2, 1]), 3)
        self.assertEqual(solution.longest_consecutive([]), 0)


if __name__ == "__main__":
    unittest.main()

# python 128-longest-consecutive-sequence.py
