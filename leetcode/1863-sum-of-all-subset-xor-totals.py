"""
Problem: 
given a list of nums, return the sum of all the XORs of subsets
E.g. [1,2,3]
Subsets are [], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]
So the sum would be 1 + 2 + 3 + (1 ^ 2) + (1 ^ 3) + (2 ^ 3) + (1 ^ 2 ^ 3)

Notes:
- think of this problem as a decision tree
- at each number, we decide whether we want to include it or not so there's 2 options for each "node"
- a path from the root to a leaf represents a subset
- if we draw every possible path, we see that there are 2^n paths 
    - there are also 2^n leafs

Time complexity: O(2^n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        

        def dfs(i, total):

            if i == len(nums):
                return total

            return dfs(i + 1, nums[i] ^ total) + dfs(i + 1, total)
        
        return dfs(0, 0)