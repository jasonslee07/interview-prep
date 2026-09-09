"""
Problem:
given a list of sorted nums and a target, find the index of the target in lgn time

Notes:
- use binary search
- make sure that the condition is <= and NOT just < because for example, we could have [1], target=1
- to handle int overflow when calculating mid, you can do l + ((r - l) // 2)
  - the (r - l) // 2 calculates half of the distance, and then we add that distance to the l to get
    the half way mark

Time complexity: O(lgn) where n is the length of nums
Auxiliary space: O(1)
"""

import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:


        start = 0
        end = len(nums) - 1

        while start <= end:
            
            mid = (start + end) // 2
            if nums[mid] < target:
                start = mid + 1
            elif nums[mid] > target:
                end = mid - 1
            else:
                return mid
        
        return -1