"""
Problem:
return all combinations that sum to target
can use an element multiple times, but there should be no duplicate combinations

Notes:
- backtracking
- at each decision we either include candidates[i] or we don't 
- if we include it, we don't move i since we can still use that element again

Time complexity: wtf
Auxiliary space: wtf
"""

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
        cur = []
        res = []
        def backtrack(i):

            if sum(cur) == target:
                res.append(cur.copy())
                return
            if sum(cur) > target or i == len(candidates):
                return
            
            # decision to include
            cur.append(candidates[i])
            backtrack(i)

            cur.pop()
            backtrack(i + 1)

        backtrack(0)
        return res