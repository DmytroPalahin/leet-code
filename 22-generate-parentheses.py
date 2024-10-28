# Given n pairs of parentheses, write a function to generate
# all combinations of well-formed parentheses

import unittest
from typing import List


class Solution:
    def generate_parenthesis(self, n: int) -> List[str]:
        # can add open parenthese if open < n
        # can add close parenthese if close < open
        # valid if open == close  == n
        stack = []
        res = []

        def backtrack(open: int, close: int) -> None:
            if open == close == n:
                res.append("".join(stack))
            if open < n:
                stack.append("(")
                backtrack(open + 1, close)
                stack.pop()
            if close < open:
                stack.append(")")
                backtrack(open, close + 1)
                stack.pop()

        backtrack(0, 0)
        return res


class TestSolution(unittest.TestCase):
    def test_generate_parenthesis(self):
        solution = Solution()

        # test cases
        self.assertCountEqual(solution.generate_parenthesis(1), ["()"])
        self.assertCountEqual(solution.generate_parenthesis(2), ["(())", "()()"])
        self.assertCountEqual(
            solution.generate_parenthesis(3),
            ["((()))", "(()())", "(())()", "()(())", "()()()"],
        )
        self.assertCountEqual(
            solution.generate_parenthesis(4),
            [
                "(((())))",
                "((()()))",
                "((())())",
                "((()))()",
                "(()(()))",
                "(()()())",
                "(()())()",
                "(())(())",
                "(())()()",
                "()((()))",
                "()(()())",
                "()(())()",
                "()()(())",
                "()()()()",
            ],
        )


if __name__ == "__main__":
    unittest.main()

# python 22-generate-parentheses.py
