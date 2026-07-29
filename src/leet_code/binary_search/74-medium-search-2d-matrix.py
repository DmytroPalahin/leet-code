# You are given an m x n integer matrix matrix with the following two properties:
# Each row is sorted in non-decreasing order
# The first integer of each row is greater than the last integer of the previous row
# Given an integer target, return true if target is in matrix or false otherwise
# You must write a solution in O(log(m * n)) time complexity

import unittest
from typing import List


class Solution:
    def search_matrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)  # rows
        n = len(matrix[0])  # columns
        low, high = 0, m * n - 1
        while low <= high:
            mid = (low + high) // 2
            row = mid // n
            column = mid - row * n
            if matrix[row][column] == target:
                return True
            elif matrix[row][column] < target:
                low = mid + 1
            else:
                high = mid - 1
        return False


class TestSolution(unittest.TestCase):
    def test_search(self):
        solution = Solution()

        # test cases
        self.assertTrue(
            solution.search_matrix(
                [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3
            )
        )
        self.assertFalse(
            solution.search_matrix(
                [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13
            )
        )


if __name__ == "__main__":
    unittest.main()

# python 74-medium-search-2d-matrix.py
