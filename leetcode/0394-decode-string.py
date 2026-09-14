"""
Problem:
given a string that represents k[content] where content is repeated k times
return the resulting string
E.g. 3[a]2[bc] -> aaabcbc
E.g. 3[a2[bc]] -> abcbcabcbcabcbc

Notes:
- traverse through the string, adding each character to a stack
- once we reach a closing bracket, we continuously pop from the stack until we reach the opening bracket
- this will give us the content to repeat
- we then continuously pop from the stack until not a digit anymore to find out what k is
- then we add the content to the stack k times
- use "".join() to connect a whole bunch of strings an array easily
- use isdigit to determine if a string is a digit representation

Time complexity: linear (it's a little confusing because of how s is structured)
Auxiliary space: linear
"""

class Solution:
    def decodeString(self, s: str) -> str:

        stck = []

        for i in range(len(s)):

            if s[i] == "]":
                
                content = ""
                while stck[-1] != "[":
                    content = stck.pop() + content

                stck.pop()

                num = ""
                while stck and stck[-1].isdigit():
                    num = stck.pop() + num
                
                stck.append(int(num)*content)
            else:
                stck.append(s[i])

        return "".join(stck)