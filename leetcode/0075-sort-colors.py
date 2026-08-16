"""
Problem:
Given an array of 0s, 1s, and 2s, sort it

Notes:
- an easy solution is the use bucket sort which is linear time and constant extra space but
  this is a two pass solution
- a one pass solution is the dutch national flag algorithm
- we partition the array, swapping 0s to the beginning and 2s to the end. 1s will naturally end
  up in the beginning
- note that we don't increment i when swapping with R since arr[R] could be a 0

Time complexity: O(n)
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        L = 0
        R = len(nums) - 1
        i = 0

        while i <= R:

            if nums[i] == 0:
                temp = nums[i]
                nums[i] = nums[L]
                nums[L] = temp
                L += 1
                i += 1
            elif nums[i] == 2:
                temp = nums[i]
                nums[i] = nums[R]
                nums[R] = temp
                R -= 1
            else:
                i += 1