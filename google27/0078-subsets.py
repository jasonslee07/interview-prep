"""
Problem:
create all subsets of nums

Notes:
- since this has to do with subsets, we'll use backtracking
- at each decision of the decision tree, we either include nums[i] or we don't

Time complexity: O(n*2^n)
Auxiliary space: O(n)
"""

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
        res = []
        cur = []

        def backtrack(i):

            if i == len(nums):
                res.append(cur.copy())
                return

            # decision to include
            cur.append(nums[i])
            backtrack(i + 1)

            cur.pop()

            # decision to not include
            backtrack(i + 1)
        
        backtrack(0)
        return res