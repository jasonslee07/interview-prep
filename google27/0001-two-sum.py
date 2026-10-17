"""
Problem:
given a list of nums, return the indices of the two elements in nums that add up to target
there is guaranteed to be exactly one answer

Notes:
- we can use a hashmap to store index -> value pairs
- we go through nums and see if target - cur element exists in hashmap, if it
  does then that is the answer
  
Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        m = {}

        for i in range(len(nums)):

            if target - nums[i] in m:
                return [i, m[target - nums[i]]]
            
            m[nums[i]] = i
        
        return None