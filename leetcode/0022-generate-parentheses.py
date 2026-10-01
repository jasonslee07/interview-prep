"""
Problem:
generate all valid combinations of n pairs of parentheses
E.g. Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

Notes:
- we can use backtracking for this and visualize a decision tree
- at each decision, we can either add a "(" if its less than n or add a ")" if its less
  than n and its less than the "(" count (as this guarantees only valid parentheses)

Time complexity: O(n*4^n)
Auxiliary space: O(n)
"""


class Solution:

    def generateParenthesis(self, n: int) -> list[str]:
    
        res = []
        cur = []

        def backtrack(openings, closings):
            nonlocal n
            if openings == n and closings == n:
                res.append("".join(cur.copy()))
                return
            
            if openings < n:
                cur.append("(")
                backtrack(openings + 1, closings)
                cur.pop()

            
            if closings < n and closings < openings:
                cur.append(")")
                backtrack(openings, closings + 1) 
                cur.pop()
            
        backtrack(0, 0)
        return res