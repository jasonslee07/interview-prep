"""
Problem:
given a sorted list of nums and a target, return the index of the target if found
if not found, then return the index of if target was inserted in the sorted order
E.g. Input: nums = [1,3,5,6], target = 2
Output: 1

Notes:
- use binary search
- if the while loop ends, the left pointer will always be at the insertion point
  since the left represents 

Time complexity: O(lgn) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1

        while l <= r:

            m = (l + r) // 2

            if target > nums[m]:
                l = m + 1
            elif target < nums[m]:
                r = m - 1
            else:
                return m
        
        return l