# You are given an m x n integer matrix matrix with the following two properties:
# Each row is sorted in non-decreasing order
# The first integer of each row is greater than the last integer of the previous row
# Given an integer target, return true if target is in matrix or false otherwise
# You must write a solution in O(log(m * n)) time complexity

import unittest


class Solution:
    def search_matrix(self, matrix: list[list[int]], target: int) -> bool:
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
    # the matrix of the LeetCode examples
    MATRIX = (
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    )

    def setUp(self) -> None:
        self.solution = Solution()

    def test_search_matrix(self) -> None:
        matrix = list(self.MATRIX)
        cases = [
            # (matrix, target, expected)
            (matrix, 3, True),  # LeetCode example 1
            (matrix, 13, False),  # LeetCode example 2: inside a row, not present
            (matrix, 1, True),  # the first cell
            (matrix, 60, True),  # the last cell
            (matrix, 7, True),  # the end of a row
            (matrix, 10, True),  # the start of a row
            (matrix, 8, False),  # between two rows
            (matrix, 0, False),  # smaller than everything
            (matrix, 61, False),  # larger than everything
            ([[5]], 5, True),  # a single cell, found
            ([[5]], 4, False),  # a single cell, not found
            ([[1, 3, 5]], 3, True),  # a single row
            ([[1, 3, 5]], 4, False),  # a single row, not found
            ([[1], [3], [5]], 5, True),  # a single column
            ([[1], [3], [5]], 2, False),  # a single column, not found
        ]
        for rows, target, expected in cases:
            with self.subTest(matrix=rows, target=target):
                self.assertEqual(self.solution.search_matrix(rows, target), expected)

    def test_search_matrix_finds_every_cell(self) -> None:
        matrix = list(self.MATRIX)
        for row in matrix:
            for target in row:
                with self.subTest(target=target):
                    self.assertTrue(self.solution.search_matrix(matrix, target))


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/binary_search/74-medium-search-2d-matrix.py
"""
