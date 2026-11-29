"""
Problem:
given a array of nums, determine the number of subarrays whose sum is k

Notes:
- we can calculate the prefix sums of the array
- at each element, notice how the subarray sum = k is the prefix sum at that current position
  minus some prefix sum at an earlier position
- but how can we find an earlier prefix sum where (current prefix - earlier prefix) = k
  in constant time?
- we can use a hashmap where we map the prefix sum to the number of arrays that have that prefix sum
- notice that we need to include 0 : 1 since a subarray is nothing at all

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

import List
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        prefix = 0
        m = {prefix : 1}
        res = 0

        for i in range(len(nums)):
            
            prefix += nums[i]
            res += m.get(prefix - k, 0)
            m[prefix] = m.get(prefix, 0) + 1

        return res