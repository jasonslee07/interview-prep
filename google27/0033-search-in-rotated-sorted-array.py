"""
Problem:
given a rotated sorted array, return the index of the target
e.g. Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4

Notes:
- we can do binary search
- notice how nums is broken up into two portions
    - we have the left portion which is sorted and we have the right portion which is sorted
    - the left portion is greater than the right portion
- at each iteration, we first check to see if we're in the left portion or right portion
    - if we're in the left portion then we check if the target is within
      the range from nums[l]...nums[mid]
      if it is then we search that range which is the left
      o.w. we search the right
    - if we're in the right portion then we check fi the target is within
      the range from nums[mid]...nums[r] 
      if it is then we search that range which is the right
      o.w. we search the left

Time complexity: O(lgn) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1

        while l <= r:
            
            mid = (l + r) // 2

            if target == nums[mid]:
                return mid

            # mid is currently in the left portion
            if nums[mid] > nums[r]:
            
                # search left
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
                

            # mid is currently in the right portion
            else:

                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        
        return -1