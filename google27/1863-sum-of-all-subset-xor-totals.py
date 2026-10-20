"""
Problem:
return the sum of all the XOR of subsets of nums

Notes:
- we're dealing with subsets so this is backtracking
- there's two decision, we either include nums[i] or we don't

Time complexity: O(2^n) where n is the size of nums
Auxiliary space: O(n)
"""

class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        
        res = 0
        cur = 0
        def backtrack(i):

            nonlocal res
            nonlocal cur
            if i == len(nums):
                res += cur
                return
            
            # first decision is to include
            cur ^= nums[i]
            backtrack(i + 1)
            cur ^= nums[i]

            # second decision is to not include
            backtrack(i + 1)

        backtrack(0)
        return res