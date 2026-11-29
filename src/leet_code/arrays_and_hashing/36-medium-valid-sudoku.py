# Determine if a 9 x 9 Sudoku board is valid
# Only the filled cells need to be validated according to the following rules:
# Each row must contain the digits 1-9 without repetition
# Each column must contain the digits 1-9 without repetition
# Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without repetition

import unittest

SIZE = 9
SUB_SIZE = 3


class Solution:
    def without_repetition(self, lst: list[str]) -> bool:
        lst_no_point = [element for element in lst if element != "."]
        lst_no_point_set = set(lst_no_point)
        return len(lst_no_point_set) == len(lst_no_point)

    def check_rows(self, board: list[list[str]]) -> bool:
        return all(self.without_repetition(row) for row in board)

    def check_columns(self, board: list[list[str]]) -> bool:
        for i in range(SIZE):
            column_i = [row[i] for row in board]
            if not self.without_repetition(column_i):
                return False
        return True

    def check_sub_boxes(self, board: list[list[str]]) -> bool:
        for i in range(SUB_SIZE):
            for j in range(SUB_SIZE):
                sub_box: list[str] = []
                for ii in range(SUB_SIZE * i, SUB_SIZE * (i + 1)):
                    sub_box.extend(board[ii][SUB_SIZE * j : SUB_SIZE * (j + 1)])
                if not self.without_repetition(sub_box):
                    return False
        return True

    def is_valid_sudoku(self, board: list[list[str]]) -> bool:
        return (
            self.check_rows(board)
            and self.check_columns(board)
            and self.check_sub_boxes(board)
        )


class TestSolution(unittest.TestCase):
    # a board is written as nine strings, one per row; "." is an empty cell
    EMPTY = (".........",) * 9
    # the board of LeetCode example 1
    VALID = (
        "53..7....",
        "6..195...",
        ".98....6.",
        "8...6...3",
        "4..8.3..1",
        "7...2...6",
        ".6....28.",
        "...419..5",
        "....8..79",
    )

    def setUp(self) -> None:
        self.solution = Solution()

    @staticmethod
    def board(
        rows: tuple[str, ...], changes: dict[tuple[int, int], str]
    ) -> list[list[str]]:
        """Build a board from its rows, then write `changes`: (row, column) -> digit."""
        cells = [list(row) for row in rows]
        for (row, column), digit in changes.items():
            cells[row][column] = digit
        return cells

    def test_is_valid_sudoku(self) -> None:
        cases = [
            # (description, rows, changes, expected)
            ("LeetCode example 1", self.VALID, {}, True),
            ("LeetCode example 2: 8 twice", self.VALID, {(0, 0): "8"}, False),
            ("empty board", self.EMPTY, {}, True),
            ("a single digit", self.EMPTY, {(4, 4): "5"}, True),
            ("twice in a row only", self.EMPTY, {(0, 0): "5", (0, 8): "5"}, False),
            ("twice in a column only", self.EMPTY, {(0, 0): "5", (8, 0): "5"}, False),
            ("twice in a box only", self.EMPTY, {(0, 0): "5", (1, 1): "5"}, False),
            ("twice in the last box", self.EMPTY, {(6, 6): "9", (8, 8): "9"}, False),
            (
                "twice in a box of a filled board",
                self.VALID,
                {(1, 1): "5", (1, 5): "8"},
                False,
            ),
            (
                "the same digit in neighbouring boxes",
                self.EMPTY,
                {(2, 2): "5", (3, 3): "5"},
                True,
            ),
            (
                "the same digit on the diagonal",
                self.EMPTY,
                {(0, 0): "5", (4, 4): "5", (8, 8): "5"},
                True,
            ),
            ("a row with all nine digits", ("123456789", *self.EMPTY[1:]), {}, True),
        ]
        for description, rows, changes, expected in cases:
            with self.subTest(description):
                board = self.board(rows, changes)
                self.assertEqual(self.solution.is_valid_sudoku(board), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/36-medium-valid-sudoku.py
"""
