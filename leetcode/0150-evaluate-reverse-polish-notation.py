"""
Problem:
given a list of tokens that represent reverse polish notation, compute the ending value
The expression will always be valid and will only have +,-,*,/ operations
The / operation should truncate to zero. So this means -3/2 = -1.5 which should round to -1 NOT -2
E.g. Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9  

Notes:
- use a stack to evaluate expression
- note that for subtraction, if we had 2 1 -, it would be 2 - 1, NOT 1 - 2
- same for division
- to have division truncate towards zero, do int(val1 / val2), NOT val1 // val2

Time complexity: O(n) where n is the length of tokens
Auxiliary space: O(n) where n is the length of tokens
"""

from typing import List
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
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