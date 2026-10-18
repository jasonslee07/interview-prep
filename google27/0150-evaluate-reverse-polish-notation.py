"""
Problem:
given a valid reverse polish notation, return the value of the expression
E.g. Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9

Notes:
- use a stack
- for division to truncate towards zero, do int(val1 / val2) NOT val1 // val2

Time complexity: O(n) where n is the size of tokens
Auxiliary space: O(n) where n is the size of tokens
"""

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        stck = []

        for tok in tokens:

            if tok == "+":
                val2 = stck.pop()
                val1 = stck.pop()
                stck.append(val1 + val2)
            elif tok == "-":
                val2 = stck.pop()
                val1 = stck.pop()
                stck.append(val1 - val2)
            elif tok == "*":
                val2 = stck.pop()
                val1 = stck.pop()
                stck.append(val1 * val2)
            elif tok == "/":
                val2 = stck.pop()
                val1 = stck.pop()
                stck.append(int(val1 / val2))
            else:
                stck.append(int(tok))

        return stck[-1]