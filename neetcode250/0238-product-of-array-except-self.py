"""
Problem:
Return an array where at each pos, the element there is the product of all elements
in nums except itself
cannot use division

Notes:
- can use prefix and postfix arrays
- instead of using arrays, we can just have a variable
- the prefix var will represent the product of everything before
- vice versa for postfix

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