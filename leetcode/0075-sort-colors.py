"""
Problem:
given array of only 0,1,2s, sort it in place

Notes:
- there's the dutch national flag algorithm which is only a 1 pass solution, but technically this
  bucket sort solution is the same time complexity and auxiliary space
- note that even though there's nested for loop, the content will only run n times total

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        arr = [0] * 3

        for num in nums:
            arr[num] += 1

        i = 0

        for j in range(len(arr)):

            for _ in range(arr[j]):
                nums[i] = j
                i += 1