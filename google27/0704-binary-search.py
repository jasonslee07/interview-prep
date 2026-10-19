"""
Problem:
given a sorted list of nums, return the index of target if exists otherwise return -1

Notes:
- since array is sorted, do binary search

Time complexity: O(lgn) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        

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
        
        return -1