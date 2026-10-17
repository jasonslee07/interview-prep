"""
Problem:
given a list of nums, return the majority element
the majority element is the element that appears the majority of the time
there is guaranteed to be a majority element

Notes:
- the easy way to do this is use a hashmap to count the freq
- however since we're guaranteed that the majority element exists we can use boyer moore's algo
- we will keep a candidate for the majority element and thd current count of that majority element
- if we come across an element that is not the candidate, then we decrement count
- if we come across element that is the candidate, then we inc count
- if count ever reaches 0, then our candidate changes to be the current element

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        majority = nums[0]
        count = 1

        for i in range(1, len(nums)):

            if nums[i] == majority:
                count += 1
            else:
                count -= 1
            
            if count == 0:
                majority = nums[i]
                count = 1
        
        return majority