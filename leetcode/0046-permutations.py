"""
Problem:
given a list of nums, return a list of all permutations of nums

Notes:
- the way we can think about it is this, we will get all permutations except the first number
  then for each of those permutations, we will insert the first number to all the different possible
  slots in each of those permutations
- so if i had a permutation [2,3] and my first number was 1
  then the spots the 1 could be is [1,2,3], [2,1,3], or [2,3,1]
- if we do this for all permutations except the first number, we will end up with all permutations overall

Time complexity: O(n^2 * n!)
Auxiliary space: O(n * n!)
"""

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        

        if len(nums) == 0:
            return [[]]

        perms = self.permute(nums[1:])
        res = []

        for p in perms:

            for i in range(len(p) + 1):
                copied = p.copy()
                copied.insert(i, nums[0])
                res.append(copied)
        
        return res