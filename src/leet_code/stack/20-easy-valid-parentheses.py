# Given a string s containing just the characters
# '(', ')', '{', '}', '[' and ']', determine if the input string is valid
# An input string is valid if:
# Open brackets must be closed by the same type of brackets
# Open brackets must be closed in the correct order
# Every close bracket has a corresponding open bracket of the same type

import unittest

OPEN_BRACKETS: set[str] = set("({[")
CLOSE_BRACKETS: set[str] = set(")}]")
PARENTHESES = "()"
CURLY = "{}"
SQUARE = "[]"


class Solution:
    def is_valid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        stack: list[str] = []
        for br in s:
            if br in OPEN_BRACKETS:
                stack.append(br)
            else:
                if len(stack) == 0:
                    return False
                opn_br: str = stack.pop()
                if not (
                    (opn_br in PARENTHESES and br in PARENTHESES)
                    or (opn_br in CURLY and br in CURLY)
                    or (opn_br in SQUARE and br in SQUARE)
                ):
                    return False
        return not stack


class TestSolution(unittest.TestCase):
    def test_is_valid(self):
        solution = Solution()

        # test cases
        self.assertTrue(solution.is_valid("()"))
        self.assertTrue(solution.is_valid("()[]{}"))
        self.assertFalse(solution.is_valid("(]"))
        self.assertFalse(solution.is_valid("(("))
        self.assertFalse(solution.is_valid("]"))
        self.assertFalse(solution.is_valid(")["))
        self.assertTrue(solution.is_valid("([])"))


if __name__ == "__main__":
    unittest.main()

# python 20-easy-valid-parentheses.py
