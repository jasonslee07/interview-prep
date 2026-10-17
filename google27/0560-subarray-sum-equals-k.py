"""
Problem:
return the # of subarrays whose sum is k

Notes:
- we can calculate prefix sums
- when we're calculating prefix sums we'll see if there's previous
  prefixes where prefix - prev prefix = k
- don't forget to add edge case of prefix 0 to count 1
- since there may be multiple subarrays of the same prefix values we map prefix -> count of that prefix

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        

        res = 0

        # maps prefix -> count
        m = {0:1}
        prefix = 0
        for i in range(len(nums)):
            prefix += nums[i]
            

            if prefix - k in m:
                res += m[prefix - k]
            m[prefix] = m.get(prefix, 0) + 1
            
        return res