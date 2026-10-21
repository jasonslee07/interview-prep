"""
Problem:
generate all possible pairs of n pair parentheses
E.g. Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

Notes:
- since we're generating all possible pairs, this is a backtracking solution
- in the decision tree, at each step for each decision we either include an opening
  paren or a closing paren
- however, we can only include an opening paren if we still have some left available
  and we can only include a closing paren if the current count of it is less than the 
  current count of the opening paren

Time complexity: wtf
Auxiliary space: O(n)
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        
        openParen = n
        closeParen = n

        res = []
        cur = []

        def backtrack():
            nonlocal openParen
            nonlocal closeParen

            if openParen == 0 and closeParen == 0:
                res.append("".join(cur))
                return

            # 2 decisions: either open paren or close paren
            if openParen > 0:

                cur.append("(")
                openParen -= 1
                backtrack()
                cur.pop()
                openParen += 1
            
            if closeParen != openParen:

                cur.append(")")
                closeParen -= 1
                backtrack()
                cur.pop()
                closeParen += 1
        
        backtrack()
        return res