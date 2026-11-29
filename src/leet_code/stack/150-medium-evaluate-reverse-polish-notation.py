# You are given an array of strings tokens that represents
# an arithmetic expression in a Reverse Polish Notation
# Evaluate the expression
# Return an integer that represents the value of the expression
# Note that:
# The valid operators are '+', '-', '*', and '/'
# Each operand may be an integer or another expression
# The division between two integers always truncates toward zero
# There will not be any division by zero
# The input represents a valid arithmetic expression
# in a reverse polish notation
# The answer and all the intermediate calculations can be represented in a 32-bit integer

import unittest


class Solution:
    def eval_rpn(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            match token:
                case "+":
                    stack.append(stack.pop() + stack.pop())
                case "-":
                    token_1 = stack.pop()
                    token_2 = stack.pop()
                    stack.append(token_2 - token_1)
                case "*":
                    stack.append(stack.pop() * stack.pop())
                case "/":
                    token_1 = stack.pop()
                    token_2 = stack.pop()
                    stack.append(int(token_2 / token_1))
                case _:
                    stack.append(int(token))
        return stack.pop()


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_eval_rpn(self) -> None:
        cases = [
            # (tokens, expected)
            (["2", "1", "+", "3", "*"], 9),  # LeetCode example 1: (2 + 1) * 3
            (["4", "13", "5", "/", "+"], 6),  # LeetCode example 2: 4 + 13 / 5
            (
                ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"],
                22,
            ),  # LeetCode example 3
            (["42"], 42),  # a single number
            (["-7"], -7),  # a negative number
            (["5", "3", "-"], 2),  # operand order: 5 - 3, not 3 - 5
            (["3", "5", "-"], -2),  # negative result
            (["2", "3", "4", "*", "+", "5", "-"], 9),  # 2 + 3 * 4 - 5
            (["7", "2", "/"], 3),  # division truncates
            (["1", "2", "/"], 0),  # result below one
            (["-7", "2", "/"], -3),  # toward zero, not down: -7 // 2 is -4
            (["7", "-2", "/"], -3),  # toward zero with a negative divisor
        ]
        for tokens, expected in cases:
            with self.subTest(tokens=tokens):
                self.assertEqual(self.solution.eval_rpn(tokens), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/stack/150-medium-evaluate-reverse-polish-notation.py
"""
