"""
Problem:
return all combinations of size k from the range [1,n]

Notes:
- at each decision we either include the element or we don't
- this is just backtracking but our array is [1,n]

Time complexity: O(k * 2^n) where n
Auxiliary space: O(n)
"""


class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        
        res = []
        cur = []

        def backtrack(i):
            
            if len(cur) == k:
                res.append(cur.copy())
                return
            if i > n:
                return  
            
            
            # decision to include
            cur.append(i)
            backtrack(i + 1)

            # decision not to include
            cur.pop()
            backtrack(i + 1)
        
        backtrack(1)
        return res