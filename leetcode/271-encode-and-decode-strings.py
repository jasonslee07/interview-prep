"""
Problem:
Given a list of strings, write an encode and decode function where the encode converts
the list of strings to a single string and the decode converts that single string back
to the list of strings. The strings can contain any character.

Notes:
- use the encoding [number]#[the string]
- must have a # in between (or some other special character) to indicate the ending of the number
- since string concatenation in python is very annoying, time complexity is actually O(n^2) but
  if we assume concatenation is O(1) then time complexity if O(n)

Time complexity: O(n) where n is the length of all strings
Auxiliary space: O(1) where n is the length of all strings
"""

import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string."""

        res = ""

        for string in strs:
            res += str(len(string)) + "#" + string

        return res

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings."""

        print(s)
        i = 0
        res = []

        while i < len(s):
            start = i
            while s[i] != "#":
                i += 1

            print(int(s[start:i]))
            end = int(s[start:i]) + i + 1
            res.append(s[i + 1 : end])

            i = end

        return res
