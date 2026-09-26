"""
Problem:
given a list of nums, return the smallest size subarray that adds up to target
All numbers are positive

Notes:
- use a sliding window approach where we extend our window when our window sum
  is less than the target
- and vice versa
- at the end, if res didn't change, then we return 0
- note that window size is j - i + 1 since its inclusive

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        i = 0
        j = 0
        res = len(nums) + 1
        locSum = nums[0]

        while i <= j and j < len(nums):

            if locSum < target:
                j += 1

                if j < len(nums):
                    locSum += nums[j]
            else:
                res = min(res, j - i + 1)
                locSum -= nums[i]
                i += 1
     
        return 0 if res > len(nums) else res