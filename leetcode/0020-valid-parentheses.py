"""
Problem:
given a string of parentheses, curly brackets, and brackets, determine if it's valid
E.g. ()[]{} is valid
E.g. ([]) is valid
E.g. ([] is not valid

Notes:
- use a stack to keep track of previous opening parentheses
- when checking for closed parenthese, don't forget to also check if stack is empty
  as we could have something like s="]"
- at the end, don't forget to check that stck length is 0 as we could have something like s="["
- can also use a hashmap to pair all the closing and opening brackets, and then we would only need two 
  if statements instead of 4, but whatever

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
            elif not stck or c != stck.pop():
                return False
        
        return len(stck) == 0