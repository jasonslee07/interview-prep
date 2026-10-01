"""
Problem:
given a list of nums, return all subsets of it

Notes:
- think about this as a decision tree, at each step we can either inlude nums[i] or not
  once we reach a leaf, we pop back up and continue to the right if possible

Time complexity: O(n*2^n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

import List
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []
        subset = []

        def dfs(i):

            if i == len(nums):
                res.append(subset.copy())
                return

            # decision to include i
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
       
        dfs(0)
        return res