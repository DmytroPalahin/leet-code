# Given n pairs of parentheses, write a function to generate
# all combinations of well-formed parentheses

import unittest


class Solution:
    def generate_parenthesis(self, n: int) -> list[str]:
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
    def setUp(self) -> None:
        self.solution = Solution()

    @staticmethod
    def is_well_formed(combination: str) -> bool:
        """Tell whether every bracket is closed and none closes too early."""
        depth = 0
        for bracket in combination:
            depth += 1 if bracket == "(" else -1
            if depth < 0:
                return False
        return depth == 0

    def test_is_well_formed(self) -> None:
        # the helper checks the long results below, so it is checked first
        cases = [
            # (combination, expected)
            ("()", True),
            ("(())()", True),
            (")(", False),  # closes before it opens
            ("())", False),  # one closing bracket too many
            ("(()", False),  # never closed
        ]
        for combination, expected in cases:
            with self.subTest(combination=combination):
                self.assertEqual(self.is_well_formed(combination), expected)

    def test_generate_parenthesis(self) -> None:
        cases = [
            # (n, expected)
            (1, ["()"]),  # LeetCode example 2
            (2, ["(())", "()()"]),
            (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),  # example 1
            (
                4,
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
            ),
        ]
        for n, expected in cases:
            with self.subTest(n=n):
                # the problem accepts the combinations in any order
                self.assertCountEqual(self.solution.generate_parenthesis(n), expected)

    def test_generate_parenthesis_for_larger_n(self) -> None:
        # the lists are too long to write out, so their properties are checked:
        # the number of combinations is the n-th Catalan number
        cases = [
            # (n, expected number of combinations)
            (5, 42),
            (6, 132),
            (7, 429),
            (8, 1430),  # the largest n allowed
        ]
        for n, expected_count in cases:
            with self.subTest(n=n):
                result = self.solution.generate_parenthesis(n)
                self.assertEqual(len(result), expected_count)
                self.assertEqual(len(set(result)), expected_count, "duplicates")
                for combination in result:
                    self.assertEqual(len(combination), 2 * n)
                    self.assertTrue(self.is_well_formed(combination), combination)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/backtracking/22-medium-generate-parentheses.py
"""
