"""
Problem:
- we want to remove all duplicates in place and then return the number of unique elements
- when we say remove all duplicates in place, we we mean is put all the unique elements
  in the beginning (with the same relative ordering) and then at the end can just be whatever
e.g. Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]

Notes:
- we have two pointers: i and j
- i will increment by one each iteration tracking where to place the unique elements
- j will increment to the next UNIQUE element each iteration

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        j = 0
        while j < len(nums):

            nums[i] = nums[j]

            while j + 1 < len(nums) and nums[j] == nums[j + 1]:
                j += 1
        
            j += 1
            i += 1

        return i