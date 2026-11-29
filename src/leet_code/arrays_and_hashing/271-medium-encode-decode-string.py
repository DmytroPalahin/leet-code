# Design an algorithm to encode a list of strings to a single string
# The encoded string is then decoded back to the original list of strings
# Please implement encode and decode

import unittest

DIVIDER = "!"


class Solution:
    def encode(self, strs: list[str]) -> str:
        res = ""
        for s in strs:
            res += str(object=len(s)) + DIVIDER + s
        return res

    def decode(self, s: str) -> list[str]:
        res: list[str] = []
        i = 0
        while i < len(s):
            j: int = i + 1
            while s[j] != DIVIDER:
                j += 1
            length = int(s[i:j])
            i: int = j + 1
            j: int = i + length
            res.append(s[i:j])
            i: int = j
        return res


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_encode(self) -> None:
        cases = [
            # (strs, expected)
            (["neet", "code"], "4!neet4!code"),
            ([""], "0!"),  # one empty string
            ([], ""),  # empty list
        ]
        for strs, expected in cases:
            with self.subTest(strs=strs):
                self.assertEqual(self.solution.encode(strs), expected)

    def test_decode(self) -> None:
        cases = [
            # (encoded, expected)
            ("4!neet4!code", ["neet", "code"]),
            ("0!", [""]),  # one empty string
            ("", []),  # empty list
            ("12!hello, world", ["hello, world"]),  # length written with two digits
        ]
        for encoded, expected in cases:
            with self.subTest(encoded=encoded):
                self.assertEqual(self.solution.decode(encoded), expected)

    def test_encode_then_decode(self) -> None:
        # the property the problem asks for: decoding returns the original list
        cases = [
            ["neet", "code", "love", "you"],  # LeetCode example 1
            ["we", "say", ":", "yes"],  # LeetCode example 2
            [],  # empty list
            [""],  # one empty string
            ["", "", ""],  # only empty strings
            ["!", "a!b", "!!"],  # strings contain the divider
            ["3!abc", "10", "0!"],  # strings look like an encoded part
            ["a" * 120, "b"],  # length written with several digits
            ["héllo wörld", "日本語", "🙂"],  # spaces and non-ASCII characters
        ]
        for strs in cases:
            with self.subTest(strs=strs):
                encoded = self.solution.encode(strs)
                self.assertEqual(self.solution.decode(encoded), strs)


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/arrays_and_hashing/271-medium-encode-decode-string.py
"""
