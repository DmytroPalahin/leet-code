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
    def setUp(self) -> None:
        self.solution = Solution()

    def test_is_valid(self) -> None:
        cases = [
            # (s, expected)
            ("()", True),  # LeetCode example 1
            ("()[]{}", True),  # LeetCode example 2
            ("(]", False),  # LeetCode example 3
            ("([])", True),  # LeetCode example 4
            ("([)]", False),  # LeetCode example 5: closed in the wrong order
            ("{[()()]}", True),  # deep nesting
            ("", True),  # empty string (outside the LeetCode constraints)
            ("]", False),  # odd length
            ("(((", False),  # odd length, only opening brackets
            ("((", False),  # never closed
            (")[", False),  # closing bracket before any opening one
            ("))((", False),  # closing brackets first, even length
            ("[}", False),  # closed by a bracket of another type
            ("{)", False),  # closed by a bracket of another type
        ]
        for s, expected in cases:
            with self.subTest(s=s):
                self.assertEqual(self.solution.is_valid(s), expected)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/stack/20-easy-valid-parentheses.py
"""
