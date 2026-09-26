"""
Problem:
given a rotated sorted array, find the min

E.g. [4,5,6,0,1,2,3] -> 0

Notes:
- notice that there's two portions of the array that are both sorted
- we want to find the inflection point (the drop off point) which is our answer
- we can use binary search to do this
- if the middle is greater than right, then we know our answer must be in the right half
    - since everything to the left is smaller than everything to the right, and we want the smallest
- if the middle is not greater than right, then we know our answer will be in left half but can
  also be the middle itself
- we keep going until we only have one element left which is guaranteed to be the inflection point
- at the end, nums[l] and nums[r] are the same since there's only one element left

Time complexity: O(lgn) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    
    
    def findMin(self, nums: list[int]) -> int:
        

        l = 0
        r = len(nums) - 1

        while l < r:

            m = (l + r) // 2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        
        return nums[l]