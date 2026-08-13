"""
Problem:
Given array of nums, return an array where each element is the product of the array except that element
E.g. arr[1,2,3], answer=[6,3,2]
You're not allowed to use the division operator

Notes:
- use prefix and postfix products
- to have O(1) auxiliary space, we instead use prefix and postfix variables instead of arrays

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1) where n is the length of nums
"""

from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res