"""
Problem:
Given sorted list of nums and a target, return the index of that target in nums
and if the target doesn't exist, return the index it WOULD be in if it did exist

Notes:
- binary search
- return left at end as its always guaranteed to be correct if target not found

Time complexity: O(lgn) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        

        l = 0
        r = len(nums) - 1

        while l <= r:
            
            m = (l + r) // 2

            if nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
            else:
                return m
        
        return l