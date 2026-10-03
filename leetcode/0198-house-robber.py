"""
Problem:
given a nums array where each element represents the money in that house, return the max money
you can steal
But you can't steal from adjacent houses

Notes:
- we can use dp
- at each house, we want the max of either stealing from this house (so that means we get the max
  of stealing from the i - 2 house) or stealing from the previous house (i - 1)

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def rob(self, nums: list[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        dp = [0] * len(nums)

        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, len(dp)):

            dp[i] = max(dp[i - 2] + nums[i], dp[i - 1])
        
        return max(dp[-1], dp[-2])