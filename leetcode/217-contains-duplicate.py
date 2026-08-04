"""
Problem:
Given nums, return true if there's any duplicates and false otherwise

Notes:
- If we want O(1) auxiliary space, then the best time complexity we can do is O(nlgn) and 
  we would sort the array and then check for each element if i + 1 is the same
- Can also make this a little more optimized by breaking out early if element exists in set
  but the time complexity is still technically the same

Time complexity: O(n)
Auxiliary space: O(n)
"""

from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        
        s = set()

        for num in nums:
            s.add(num)

        return len(s) != len(nums)