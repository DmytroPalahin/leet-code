# Given an integer array nums and an integer k, return the k most frequent elements
# You may return the answer in any order

import unittest
from typing import List


class Solution:
    def top_k_frequent(self, nums: List[int], k: int) -> List[int]:
        nums_set = set(nums)
        nums_freq = {}

        while nums_set:
            element = nums_set.pop()
            nums_freq[element] = nums.count(element)

        # sorting the dictionary by values in descending order
        nums_freq = dict(
            sorted(nums_freq.items(), key=lambda item: item[1], reverse=True)
        )
        return [list(nums_freq.keys())[i] for i in range(k)]


class TestSolution(unittest.TestCase):
    def test_top_k_frequent(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2])
        self.assertEqual(solution.top_k_frequent([1], 1), [1])


if __name__ == "__main__":
    unittest.main()

# python 347-medium-top-k-frequent-elements.py
