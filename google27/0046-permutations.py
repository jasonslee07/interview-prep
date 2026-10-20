"""
Problem:
generate all permutations of nums

Notes:
- use backtracking
- at each step we have a decision for each num not already in our permutation

Time complexity: O(n * n!)
Auxiliary space: O(n)
"""

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        
        cur = []
        res = []
        s = set()

        def backtrack(i):

            if i == len(nums):
                res.append(cur.copy())
                return
            
            # decision to include
            for num in nums:

                if num not in s:
                    s.add(num)
                    cur.append(num)
                    backtrack(i + 1)
                    cur.pop()
                    s.remove(num)
        
        backtrack(0)
        return res


