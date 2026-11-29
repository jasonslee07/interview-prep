"""
Problem:
given a string s that contains (){}[], determine if the parentheses are valid
e.g. Input: s = "([])"
Output: true
e.g. Input: s = "([)]"
Output: false

Notes:
- we can use a stack
- when we come across an opening parantheses, we add to the stack the corresponding closing one
- when we come across some closing parantheses, we check to see if the top of the stack is equal to it
- notice that when popping from the stack, we also need to make sure the stack is not empty
- at the end, we could have stuff left in our stack which would mean not every parentheses was matched
  so we return False if stck is not empty and true otherwise

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def isValid(self, s: str) -> bool:
        
        stck = []

        for c in s:

            if c == "(":
                stck.append(")")
            elif c == "[":
                stck.append("]")
            elif c == "{":
                stck.append("}")
            elif not stck or stck.pop() != c:
                return False
        
        return not stck