"""
Problem:
Given nums, move all occurences of val in nums to the back of nums (so remove all occurences of val in place)
And then return the length of the new subarray
e.g. [3,2,2,3] val=3 ---> [2,2,3,3] return 2

Notes:
- the i += 1 needs to be in an else because if it isn't then in a scenario like
  [3,2,2,3] val=3, the swap will be swapping a 3 with a 3

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""


from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        i = 0
        j = len(nums) - 1

        while i <= j:

            if nums[i] == val:
                temp = nums[i]
                nums[i] = nums[j]
                nums[j] = temp

                j -= 1

            else:
                i += 1
        
        return i