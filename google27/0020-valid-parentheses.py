"""
Problem:
given a string of parentheses
- ()
- {}
- []
determine if its valid
E.g. Input: s = "()[]{}"
Output: true

E.g. Input: s = "([)]"
Output: false

Notes:
- we can use a stack to keep track of what the next closing parentheses should be
- remember that we have to check the edge case if the stack is empty when we're trying to pop
- remember that at the end we have to check that the stack is empty for it to be valid

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def isValid(self, s: str) -> bool:
        
        stck = []

        for c in s:

            if c == "(":
                stck.append(")")
            elif c == "{":
                stck.append("}")
            elif c == "[":
                stck.append("]")
            elif not stck or stck.pop() != c:
                return False

        return True if not stck else False