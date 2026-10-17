"""
Problem:
given a list of nums of only 0,1,2, sort it

Notes:
- an easy way to do this is to use bucket sort where we count the freq of each 0,1,2
  and then we can just put it in nums
- however, this is a two pass solution
- a one pass solution is to partition the array
- we will have a left pointer where everything to the left will be 0
- and we will have a right pointer where everything to the right will be 2
- we will go through the array while i <= r
- if arr[i] == 0 then we swap with l
- if arr[i] == 2 then we swap with r
- when swapping with r, dont increment i since theres an edge case where the swapped element could be a 0

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
    
        i = 0
        l = 0
        r = len(nums) - 1

        while i <= r:

            if nums[i] == 0:
                tmp = nums[i]
                nums[i] = nums[l]
                nums[l] = tmp
                l += 1
            elif nums[i] == 2:
                tmp = nums[i]
                nums[i] = nums[r]
                nums[r] = tmp
                r -= 1
                i -= 1

            i += 1