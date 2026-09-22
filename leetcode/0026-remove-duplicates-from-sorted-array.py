"""
Problem:
given array of sorted nondecreasing order, remove the duplicates
and when we say remove the duplicates, what we mean is put all the unique values in the front
and then return an integer that represents the number of unique values
E.g. Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]

Notes:
- we have two pointers, i for keeping track of the insertion positions
  and then j for going through the array, finding all the unique elements
- ts looks a lot easier than it is

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        

        i = 1

        for j in range(1, len(nums)):

            if nums[j] != nums[j - 1]:
                nums[i] = nums[j]
                i += 1
        
        return i