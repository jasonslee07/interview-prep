"""
Problem:
given the following list of operations, return the sum of scores after all ops applied
+ means add a new score thats the sum of the prev two scores
D means add a new score thats double the prev score
C means delete the prev score
some number means add it to the list of scores

Notes:
- we can use a stack to track the operations
- when op is C, we just pop from stack
- remember that convert to int when adding to stack

Time complexity: O(n) where n is the size of operations
Auxiliary space: O(n) where n is the size of operations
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

        res = 0
        for num in stck:
            res += num
        
        return res