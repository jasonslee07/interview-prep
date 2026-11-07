"""
Problem:
given a list of nums, we want to remove all occurences of val in place
what this means is that we should put all the elements != val in the beginning
and then whatever is after that doesn't matter
We want to return the number of elements != val
e.g. Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]

Notes:
- we can have two pointers
    - one pointer will just go through the array normally
    - and then another pointer will point at the position where we move elements to
- note that it's ok to completely replace the element at nums[i] (we don't have to swap)
  since we already processed what was al nums[i] with the j pointer

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        

        i = 0 

        for j in range(len(nums)):

            # we want to swap i and j
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
            
        return i