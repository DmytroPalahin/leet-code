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
    def test_eval_rpn(self):
        solution = Solution()

        # test cases
        self.assertEqual(solution.eval_rpn(["2", "1", "+", "3", "*"]), 9)
        self.assertEqual(solution.eval_rpn(["4", "13", "5", "/", "+"]), 6)
        self.assertEqual(
            solution.eval_rpn(
                ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
            ),
            22,
        )


if __name__ == "__main__":
    unittest.main()

# python 155-evaluate-reverse-polish-notation.py
