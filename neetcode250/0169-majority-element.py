"""
Problem:
given a list of nums where a majority number is guaranteed to appear, return that majority number
e.g. Input: nums = [2,2,1,1,1,2,2]
Output: 2

Notes:
- use Boyer Moore voting algorithm
- we have a candidate for the majority element and we go through nums incrementing a count
  if it matches that candidate and decrements otherwise. If the count ever reaches 0, then we 
  have a new candidate
- we know that the majority element is guaranteed to be in the input
    - so we can visualize the input as two parts: the majority element, and everything not that
    - notice how no matter how the numbers are arranged, our count will always end up positive 
      with the candidate being the majority element

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        res = nums[0]
        count = 1

        for i in range(1, len(nums)):

            if nums[i] == res:
                count += 1
            else:
                count -= 1

                if count == 0:
                    count = 1
                    res = nums[i]
        
        return res