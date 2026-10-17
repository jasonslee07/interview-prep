"""
Problem:
implement encode and decode where encode takes a list of strings converts it to a string
and decode takes that string and converts it back to the original list of strings

Notes:
- we can have the format [len of string]#[string]

Time complexity: O(n) where n is the length of all strings in strs
Auxiliary space: O(n) for encode() where n is the length of all strings in strs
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

            j = i

            while s[j] != "#":
                j += 1
            
            end = j + 1 + int(s[i:j])
            res.append(s[j + 1:end])
            i = end
        
        return res

        


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))
