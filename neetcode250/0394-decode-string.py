"""
Problem:
we are given a string and we need to decode it
the string is in the format k[encoded_string]
note that encoded_string could have nested structures
note that k isn't needed if the encoded_string is only there once

Notes:
- we can use a stack
- we keep adding to the stack till we hit a "]"
    - we then keep popping from our stack, saving this info as our content, until we reach the "["
    - we then keep popping from our stack, saving this info as k, until we reach a non digit
- store the encoded_string and k in an array at first, and then join it later

Time complexity: it's complicated... we'll just say its linear
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def decodeString(self, s: str) -> str:
        
        stck = []
        for c in s:

            if c != "]":
                stck.append(c)
            else:

                contentArr = []
                while stck and stck[-1] != "[":
                    contentArr.append(stck.pop())
                kArr = []
                stck.pop()
                while stck and stck[-1].isdigit():
                    kArr.append(stck.pop())
                
                content = "".join(contentArr[::-1])
                k = int("".join(kArr[::-1]))
                
                stck.append(content * k)

        return "".join(stck)