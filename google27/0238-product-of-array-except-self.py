"""
Problem:
return a result where each element is the product of all elements in nums except that num
E.g. Input: nums = [1,2,3,4]
Output: [24,12,8,6]

Notes:
- use prefix products and postfix products
- notice that at each element, the total product of everything except that one is the product
  of the left portion and right portion

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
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