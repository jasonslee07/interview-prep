"""
Problem:
given a list of nums, return the indices of the corresponding numbers that add up to target
there's guaranteed to be exactly one solution

Notes:
- use a hashmap that maps the element -> index
- we go through nums, and we search if the complement is in the hashmap

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        

        m = {}

        for i in range(len(nums)):

            if target - nums[i] in m:
                return [m[target - nums[i]], i]
            
            m[nums[i]] = i