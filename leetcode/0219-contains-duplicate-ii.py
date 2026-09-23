"""
Problem:
given list of nums and integer k, are there any duplicates in any window of size k + 1 in the array
E.g. Input: nums = [1,2,3,1], k = 3
Output: true

Notes:
- we can use sliding window here
- first part is extending the window to k + 1
- and then second part is moving that window

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(k)
"""

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        s = set()

        i = 0
        while i < len(nums) and i <= k:

            if nums[i] in s:
                return True
            s.add(nums[i])
            i += 1
        
        s.remove(nums[0])

        while i < len(nums):


            if nums[i] in s:
                return True

            s.add(nums[i])
            s.remove(nums[i - k])
            i += 1
            
        return False