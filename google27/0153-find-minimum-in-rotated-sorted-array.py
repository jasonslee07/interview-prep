"""
Problem:
given a rotated sorted array, we want to return the min
e.g. Input: nums = [3,4,5,1,2]
Output: 1

Notes:
- we can use binary search
- notice that the array can been seen as two portions, the left portion before
  the inflection point (the min) and the right portion after the inflection point
- both portions are sorted
- notice how the min is always in the right portion
- if the right pointer is greater than the middle, that means we are currently in the left portion
  so we want to explore right
- otherwise, we want to explore left
    - notice that its r = m, not r = m - 1 since we could have something like [4,5,0,1,2]
      so we don't want to elimnate the middle yet
- at the end, we will have a subarray of size 1, and that element is our res
- at the end, we can return either nums[l] or nums[r] it doesn't matter

Time complexity: O(lgn) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def findMin(self, nums: list[int]) -> int:
        
        l = 0
        r = len(nums) - 1

        while l < r:

            mid = (l + r) // 2

            # min is in the right portion
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
            
        return nums[r]