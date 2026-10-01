"""
Problem:
given a list of nums that may contain duplicates, return all UNIQUE permutations of nums

Notes:
- its pretty much the same thing as regular permutations
- the only difference is that we're gonna add a rule
- a newcomer is not allowed to stand behind its twin 

Time complexity: O(n^2 * n!)
Auxiliary space: O(n * n!)
"""

class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:


        if len(nums) == 0:
            return [[]]

        perms = self.permuteUnique(nums[1:])
        res = []

        # goes through all permutations
        for p in perms:

            # goes through all positions in a permutation
            for i in range(len(p) + 1):

                if i - 1 >= 0 and nums[0] == p[i - 1]:
                    break

                copy = p.copy()
                copy.insert(i, nums[0])
                res.append(copy)

        return res