# Design an algorithm to encode a list of strings to a single string
# The encoded string is then decoded back to the original list of strings
# Please implement encode and decode

from typing import List

DIVIDER = "!"


class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + DIVIDER + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i + 1
            while s[j] != DIVIDER:
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        return res


# python 271-medium-encode-decode-string.py
