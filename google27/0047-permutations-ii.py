"""
Problem:
given a list of nums which may have duplicates, return all unique permutations

Notes:
- in our decision tree, our decisions should be the unique keys so we will have a hashmap
  that maps the value to the count
- each time we decide to use a key, we will dec the count

Time complexity: O(n * n!)
Auxiliary space: O(n)
"""

class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        
        res = []
        cur = []
        m = {}

        for num in nums:
            m[num] = m.get(num, 0) + 1

        def backtrack():

            if len(cur) == len(nums):
                res.append(cur.copy())
                return

            for key in m:
                
                if m[key] > 0:
                    cur.append(key)
                    m[key] -= 1
                    backtrack()
                    cur.pop()
                    m[key] += 1
        
        backtrack()
        return res

