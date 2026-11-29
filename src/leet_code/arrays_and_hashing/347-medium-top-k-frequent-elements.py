# Given an integer array nums and an integer k, return the k most frequent elements
# You may return the answer in any order

import unittest


class Solution:
    def top_k_frequent(self, nums: list[int], k: int) -> list[int]:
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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_top_k_frequent(self) -> None:
        cases = [
            # (nums, k, expected)
            ([1, 1, 1, 2, 2, 3], 2, [1, 2]),  # LeetCode example 1
            ([1], 1, [1]),  # LeetCode example 2: a single number
            ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),  # LeetCode example 3
            ([4, 4, 4, 5, 5, 6], 1, [4]),  # only the most frequent one
            ([7, 7, 7, 7], 1, [7]),  # one number repeated
            ([1, 2, 3], 3, [1, 2, 3]),  # k is the number of distinct values
            ([-1, -1, 2, 2, 2, 3], 2, [2, -1]),  # negative numbers
            ([5, 3, 5, 3, 5, 1], 2, [5, 3]),  # equal numbers are not neighbours
        ]
        for nums, k, expected in cases:
            with self.subTest(nums=nums, k=k):
                # the problem accepts the answer in any order
                self.assertCountEqual(self.solution.top_k_frequent(nums, k), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/347-medium-top-k-frequent-elements.py
"""
