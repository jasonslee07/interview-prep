"""
Problem:
given an array of only 0,1,2s, sort it

Notes:
- one way to do this is to count the freq of 0,1,2 and then just modify nums
  but this is a two pass solution
- we can have a left and right pointer
  and then an i pointer that just goes through the array until r
  if the cur element is a 0, then we want to swap it with the left
  if the cur element is a 2, then we want to swap it with the right
  when swapping with the right, that original right val could have been a 
  2 or 0 so we don't want to increment i yet

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        l = 0
        r = len(nums) - 1
        i = 0

        while i <= r:

            if nums[i] == 0:

                tmp = nums[l]
                nums[l] = nums[i]
                nums[i] = tmp

                l += 1
                i += 1

            elif nums[i] == 2:

                tmp = nums[r]
                nums[r] = nums[i]
                nums[i] = tmp

                r -= 1
            else:
                i += 1