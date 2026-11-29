# Design an algorithm to encode a list of strings to a single string
# The encoded string is then decoded back to the original list of strings
# Please implement encode and decode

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


"""
uv run python src/leet_code/arrays_and_hashing/271-medium-encode-decode-string.py
"""
