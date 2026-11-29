"""
Problem:
we are given a list of scores/operations of the following
- "+" means to add a new score of the sum of the previous two scores
- "D" means to add a new score of the previous score * 2
- "C" means to invalidate the previous score
- a score to add
At the end, we want to return the sum of all the scores

Notes:
- we can use a stack to easily handle the invalidations
- if + then we just add to the stack the sum of the prev two values from stack
- if D then we just add to the stack double the prev value from stack
- if C then we pop from stack
- anything else, then it must be a number so we convert it to an int (since it's originally a string) and add to stack
- don't forget that we need to return the SUM of everything in our stack

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def calPoints(self, operations: list[str]) -> int:
        
        stck = []

        for op in operations:

            if op == "+":
                stck.append(stck[-1] + stck[-2])
            elif op == "D":
                stck.append(stck[-1] * 2)
            elif op == "C":
                stck.pop()
            else:
                stck.append(int(op))
        
        return sum(stck)