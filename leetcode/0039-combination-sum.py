"""
Problem:
given a list of nums, get all combinations of nums that add up to target
E.g. Input: candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]

Notes:
- at each decision in the decision tree, we can either include the current element or not include it
  if we include it, then we don't increment i as we might include that element again in the future
  if we don't include it, then we increment i

Time complexity: O(2^t) where t is target
Auxiliary space: O(n + t)
"""

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
        res = []
        subset = []
        sumVal = 0

        def dfs(i):
            nonlocal sumVal

            if i == len(candidates):
                return
            if sumVal > target:
                return
            if sumVal == target:
                res.append(subset.copy())
                return
            

            # include element
            subset.append(candidates[i])
            sumVal += candidates[i]
            dfs(i)

            popped = subset.pop()
            sumVal -= popped
            dfs(i + 1)

        dfs(0)
        return res