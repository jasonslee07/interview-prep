"""
Problem:
we are given a string s in the format k[encoded_string]
where it could be nested so it could be
k[k[encoded_string]k[encoded_string]]
return the string after decoding it
E.g. Input: s = "3[a2[c]]"
Output: "accaccacc"
E.g. Input: s = "2[abc]3[cd]ef"
Output: "abcabccdcdcdef"

Notes:
- we can use a stack
- we will traverse through s and if the character is not an ending bracket
  then we will just add it to the stack
- if it is an ending bracket then we will repeadtely pop from stack while it isn't opening
  bracket to get the content of the encoded string
- we will then pop from stack while top is digit so that we can get k
- we then append to stack k * encoded string

Time complexity: linear (it's complicated)
Auxiliary space: linear (it's complicated)
"""

class Solution:
    def decodeString(self, s: str) -> str:
        
        stck = []

        for c in s:

            if c == "]":

                content = ""
                while stck[-1] != "[":
                    content = stck.pop() + content
                
                stck.pop()

                k = ""
                while stck and stck[-1].isdigit():
                    k = stck.pop() + k
                
                stck.append(int(k) * content)

            else:
                stck.append(c)
        
        return "".join(stck)