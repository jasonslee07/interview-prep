"""
Problem:
Given nums and target, return the indices of 2 elements that add up to target

Notes:
- Use a hashmap
- When seeing if target - nums[i] exists in hashmap, we have to do != None and not just
  if m.get(target - nums[i]):
  because if m.get(target-nums[i]) equals 0, then it returns false
- Can also just do if target-nums[i] in m

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        m = {}

        for i in range(len(nums)):

            if m.get(target - nums[i]) != None:
                return [m.get(target-nums[i]), i]
            
            m[nums[i]] = i

        return None