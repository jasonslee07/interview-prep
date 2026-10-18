"""
Problem:
given a list of nums, rotate it k times
E.g. Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]

Notes:
- notice how we an get the answer by reversing the list, and then reversing the 
  first k elements and then reversing the remaining elements
- mod k by the length of nums in the beginning

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        def reverseNums(i, j):

            while i < j:
                tmp = nums[i]
                nums[i] = nums[j]
                nums[j] = tmp
                i += 1
                j -= 1

        k = k % len(nums)
        reverseNums(0, len(nums) - 1)
        reverseNums(0, k - 1)
        reverseNums(k, len(nums) - 1)