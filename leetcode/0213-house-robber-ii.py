"""
Problem:
give list of nums representing the amount fo money at each house, we want to maximize how much
we steal
we can't steal from adjacent houses
the houses in this case are in a circle so nums[0] is considered adjacent to nums[-1]

Notes:
- this is the same as house robber 1 but all we have to do is call it twice on the subarrays,
  one of them being not including the first element, and one of them being not including the last element
- we then just take the max of those two results

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def rob(self, nums: list[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        
        def robHelper(nums: list[int]):

            dp = [0] * len(nums)
            dp[0] = nums[0]
            dp[1] = max(nums[0], nums[1])

            for i in range(2, len(nums)):
                dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])
            
            return max(dp[-1], dp[-2])

        return max(robHelper(nums[0:len(nums) - 1]), robHelper(nums[1:len(nums)]))