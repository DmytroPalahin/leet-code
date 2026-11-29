# Given an unsorted array of integers nums, return the length
# of the longest consecutive elements sequence
# You must write an algorithm that runs in O(n) time

import unittest


class Solution:
    def longest_consecutive(self, nums: list[int]) -> int:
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
            max_length = max(max_length, len(sub_seq))
        return max_length


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_longest_consecutive(self) -> None:
        cases = [
            # (nums, expected)
            ([100, 4, 200, 1, 3, 2], 4),  # LeetCode example 1: 1 to 4
            ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),  # LeetCode example 2: 0 to 8
            ([], 0),  # empty list
            ([7], 1),  # a single number
            ([5, 5, 5], 1),  # one number repeated
            ([3, 2, 2, 2, 1], 3),  # duplicates inside a sequence
            ([1, 3, 5, 7], 1),  # no two consecutive numbers
            ([-2, -1, 0, 1], 4),  # negative numbers, across zero
            ([1, 2, 3, 10, 11], 3),  # two sequences, the first is longer
            ([10, 11, 1, 2, 3, 4, 5], 5),  # two sequences, the second is longer
            ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),  # unsorted: 3 to 9
        ]
        for nums, expected in cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.longest_consecutive(nums), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/128-medium-longest-consecutive-sequence.py
"""
