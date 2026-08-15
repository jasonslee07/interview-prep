"""
Problem:
given an array of nums, return the majority element which is the element that appears
more than half the time
It is guaranteed that there will be a majority element

Notes:
- the naive way would be the store the frequency of each element in a hashmap, and then it's easy
  to find the majority element. The time complexity is linear but the auxiliary space is also linear
- a way to do this in linear time and constant extra space is to keep a count of the current candidate for
  the majority element
	- we start by initializing the first element of the array as the candidate
    - we then iterate through the array and when the cur equals the candidate, we increment count
	  and when it doesn't equal, we decrement
    - if count ever goes below 0, then we have a new candidate which is the cur element
    - this algorithm is called boyer moore's algorithm
    - this algorithm only works with finding the MAJORITY element
    - if we were finding the most frequency element, this algorithm wouldn't work
    
Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        res = nums[0]
        count = 1

        for i in range(1, len(nums)):

            if nums[i] == res:
                count += 1
            else:
                count -= 1
            
            if count < 0:
                res = nums[i]
                count = 1
        
        return res