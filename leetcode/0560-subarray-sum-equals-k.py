"""
Problem:
Given array of nums and an integer k, return how many contiguous subarrays exist in nums that
sum up to k

Notes:
- use prefix sums to store already calculated work
- we iterate through the array and at each position, we first calculate the prefix sum of that position
  and then we see if there is a previous prefix sum where if taken out, it would equal k
  so in other words we're looking for if current prefix - a previous prefix = k
  and there may be multiple solutions for a previous prefix
  We use a hashmap to store all the previous prefixes so we have constant lookup time
- note that we have to initialize the hashmap to 0 -> 1 as there is one prefix of 0 in the beginning

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        
        prefixes = {0 : 1}
        res = prefixes.get(nums[0] - k, 0)
        prefixes[nums[0]] = prefixes.get(nums[0], 0) + 1

        for i in range(1, len(nums)):

            nums[i] += nums[i - 1]
            res += prefixes.get(nums[i] - k, 0)
            prefixes[nums[i]] = prefixes.get(nums[i], 0) + 1
        
        return res