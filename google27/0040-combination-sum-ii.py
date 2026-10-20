"""
Problem:
include all combinations that add up to target
each candidate can only be used once
all combinations should be unique

Notes:
- same thing as combinations problem
- but when we decide to not include, we want to go to the next unique element
- so we should first sort the array

Time complexity: O(n * 2^n)
Auxiliary space: O(n)
"""

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        
        candidates.sort()
        res = []
        cur = []

        def backtrack(i):
            
            s = sum(cur)
            if s == target:
                res.append(cur.copy())
                return
            if i == len(candidates) or s > target:
                return
            

            # decision to include
            cur.append(candidates[i])
            
            backtrack(i + 1)

            # decision not to include
            cur.pop()
            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1
            backtrack(i + 1)
        
        backtrack(0)
        return res