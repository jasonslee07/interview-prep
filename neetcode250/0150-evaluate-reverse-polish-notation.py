"""
Problem:
given a list of tokens represented as Reverse Polish Notation, we want to evaluate it

Notes:
- reverse polish notation is in the form val1 val2 op where we do val1 op val2
- can use a stack for this
- division needs to truncate towards 0 so we can just do //, we need to do int(/)
- the order of the pop matters for subtraction and division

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

        return stck[0]