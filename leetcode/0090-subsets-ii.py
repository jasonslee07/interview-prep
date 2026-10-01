"""
Problem:
given nums, generate all unique subsets

Notes:
- at each decision, we have two options: we either include the current element or we don't include
  the current element
- if we don't include the current element, we want to go to the next distinct element so we don't
  have duplicates
- this means that we should have a loop that traverses to the next distinct element
- this also means we should sort the array in the beginning

Time complexity: O(n*2^n)
Auxiliary space: O(2^n)
"""

class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        
        nums.sort()
        res = []
        cur = []

        def dfs(i):


            if i == len(nums):
                res.append(cur.copy())
                return
            
            # decision to include i
            cur.append(nums[i])
            dfs(i + 1)

            # decision to not include i
            cur.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(i + 1)

        dfs(0)

        return res