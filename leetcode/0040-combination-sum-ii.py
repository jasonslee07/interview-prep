"""
Problem:
given a list of nums, return all UNIQUE combinations that add up to target
an element may not be used more than once in a combination

Notes:
- to handle the uniqueness part of this, we first sort the array
    - notice that this will also give us the sorted nature in the output
- at each decision, we can deicide whether we want to include the element or not include it
    - if we don't include the element, we want to keep incrementing i until we reach a different
      value

Time complexity: O(n*2^n)
Auxiliary space: O(n)
"""

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        

        candidates.sort()

        res = []
        cur = []
        sumCur = 0

        def dfs(i):
            nonlocal sumCur

            if sumCur == target:
                res.append(cur.copy())
                return
            if i == len(candidates) or sumCur > target:
                return
            
            
            # decision to include
            cur.append(candidates[i])
            sumCur += candidates[i]
            dfs(i + 1)

            # decision to not include
            popped = cur.pop()
            sumCur -= popped
            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1)

        dfs(0)

        return res