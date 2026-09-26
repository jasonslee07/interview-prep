"""
Problem:
given a sorted rotated array and a target, return the index of that target
if it doesn't exist then return -1
E.g. Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4


Notes:
- we can split this problem into two parts
    - first part is finding the inflection point, so we basically split our array into
      two sorted portions
    - then we can easily determine if the target is in the first or second portion
    - then we can perform binary search on that portion
- there's a way to do this in one pass, but I think this solution is more intuitive

Time complexity: O(lgn) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        # find the inflection point

        l = 0
        r = len(nums) - 1

        while l < r:

            m = (l + r) // 2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        

        # we check the left portion
        if target > nums[-1]:
            l = 0
            r -= 1
        else:
            r = len(nums) - 1

        while l <= r:
            
            m = (l + r) // 2
            if nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
            else:
                return m
        
        return -1