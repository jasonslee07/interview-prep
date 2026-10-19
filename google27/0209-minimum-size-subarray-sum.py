"""
Problem:
given a list of nums, return the smallest size subarray whose sum is greater than
or equal to target

Notes:
- sliding window
- add the right pointer first before starting to shrink

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        

        
        i = 0
        res = len(nums) + 1
        win = 0

        for j in range(len(nums)):
            
            win += nums[j]

            while win >= target:

                res = min(res, j - i + 1)
                win -= nums[i]
                i += 1
            
        return 0 if res == len(nums) + 1 else res