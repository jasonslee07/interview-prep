"""
Problem:
return all subsets of nums
nums may have duplicates
we want to return all unique subsets

Notes:
- we can sort the array
- we will do backtracking since this is a subset problem
- at each step, there are 2 decisions, we either include nums[i] or we don't include nums[i]
- if we don't include nums[i], we want to go to the next unique element

Time complexity: O(n * 2^n)
Auxiliary space: O(n)
"""

class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        
        nums.sort()
        res = []
        cur = []

        def backtrack(i):

            if i == len(nums):
                res.append(cur.copy())
                return

            # decision to include
            cur.append(nums[i])
            backtrack(i + 1)

            # decision not to include
            cur.pop()
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1)
        
        backtrack(0)
        return res