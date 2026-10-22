"""
Problem:
given a list of nums, we want to remove all occurences of val in place
so we just want to move all occurences of val to the end of the array
and then return the new length of the array
we don't care whats at the end of the array
E.G. Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]

Notes:
- we will have two pointers
- one will just traverse through the array normally and the other one will be at 
  all the positions to swap with nums[j]
- note that we don't actually have to swap the vars, we can just do nums[i] = nums[j]

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        
        i = 0

        for j in range(len(nums)):

            # swap with i
            if nums[j] != val:
                tmp = nums[i]
                nums[i] = nums[j]
                nums[j] = tmp
                i += 1
            
        return i