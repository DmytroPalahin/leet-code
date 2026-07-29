# Determine if a 9 x 9 Sudoku board is valid
# Only the filled cells need to be validated according to the following rules:
# Each row must contain the digits 1-9 without repetition
# Each column must contain the digits 1-9 without repetition
# Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without repetition

import unittest
from typing import List

SIZE = 9
SUB_SIZE = 3


class Solution:
    def without_repetition(self, lst: List[int]) -> bool:
        lst_no_point = [element for element in lst if element != "."]
        lst_no_point_set = set(lst_no_point)
        return len(lst_no_point_set) == len(lst_no_point)

    def check_rows(self, board: List[List[int]]) -> bool:
        for i in range(SIZE):  # noqa: SIM110
            if not self.without_repetition(board[i]):
                return False
        return True

    def check_columns(self, board: List[List[int]]) -> bool:
        for i in range(SIZE):
            column_i = [row[i] for row in board]
            if not self.without_repetition(column_i):
                return False
        return True

    def check_sub_boxes(self, board: List[List[int]]) -> bool:
        for i in range(SUB_SIZE):
            for j in range(SUB_SIZE):
                sub_box = []
                for ii in range(SUB_SIZE * i, SUB_SIZE * (i + 1)):
                    for jj in range(SUB_SIZE * j, SUB_SIZE * (j + 1)):
                        sub_box.append(board[ii][jj])
                if not self.without_repetition(sub_box):
                    return False
        return True

    def is_valid_sudoku(self, board: List[List[int]]) -> bool:
        return (
            self.check_rows(board)
            and self.check_columns(board)
            and self.check_sub_boxes(board)
        )


class TestSolution(unittest.TestCase):
    def test_top_k_frequent(self):
        solution = Solution()

        # test cases
        self.assertTrue(
            solution.is_valid_sudoku(
                [
                    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                    [".", "9", "8", ".", ".", ".", ".", "6", "."],
                    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                    [".", "6", ".", ".", ".", ".", "2", "8", "."],
                    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                ]
            )
        )
        self.assertFalse(
            solution.is_valid_sudoku(
                [
                    ["8", "3", ".", ".", "7", ".", ".", ".", "."],
                    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                    [".", "9", "8", ".", ".", ".", ".", "6", "."],
                    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                    [".", "6", ".", ".", ".", ".", "2", "8", "."],
                    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                ]
            )
        )
        self.assertFalse(
            solution.is_valid_sudoku(
                [
                    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                    ["6", "5", ".", "1", "9", "8", ".", ".", "."],
                    [".", "9", "8", ".", ".", ".", ".", "6", "."],
                    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                    [".", "6", ".", ".", ".", ".", "2", "8", "."],
                    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                ]
            )
        )
        self.assertFalse(
            solution.is_valid_sudoku(
                [
                    [".", ".", "4", ".", ".", ".", "6", "3", "."],
                    [".", ".", ".", ".", ".", ".", ".", ".", "."],
                    ["5", ".", ".", ".", ".", ".", ".", "9", "."],
                    [".", ".", ".", "5", "6", ".", ".", ".", "."],
                    ["4", ".", "3", ".", ".", ".", ".", ".", "1"],
                    [".", ".", ".", "7", ".", ".", ".", ".", "."],
                    [".", ".", ".", "5", ".", ".", ".", ".", "."],
                    [".", ".", ".", ".", ".", ".", ".", ".", "."],
                    [".", ".", ".", ".", ".", ".", ".", ".", "."],
                ]
            )
        )


if __name__ == "__main__":
    unittest.main()

# python 36-medium-valid-sudoku.py
