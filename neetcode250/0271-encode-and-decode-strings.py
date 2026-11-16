"""
Problem:
we want to design encode and decode, where for encode we are given a list of strings
and we must encode those list of strings to a single string
and then decode will take that single string and decode it back to the original list of strings

Notes:
- for each string, we will have "[len of string]#"
- we need some delimeter to know the number for len of string
    - note that it doesn't have to be #, it can be anything
- when encoding, use a list and append to that, then join it all at the end
    - this will give us O(n) time
    - if we had a string, and kept appending to it, since strings are immutable, it would
      be O(n^2) time

Time complexity:
- encode: O(n) where n is the length of all internal strings
- decode: O(n) where n is the length of s

Auxiliary space:
- encode: O(k) where k is the # of strings in strs
- decode: O(1)
"""

import List
class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        res = []

        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings.
        """

        res = []
        i = 0
        
        while i < len(s):

            j = i + 1
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            res.append(s[j + 1: j + 1 + length])
            i = j + 1 + length
        
        return res


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))