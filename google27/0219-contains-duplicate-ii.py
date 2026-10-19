"""
Problem:
determine if there's any duplicates in the window size of k + 1 in nums

Notes:
- sliding window and we'll have a hashset with elements inside our window

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(k)
"""

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        s = set()
        i = 0

        for j in range(len(nums)):
            
            if j - i > k:
                s.remove(nums[i])
                i += 1
            
            if nums[j] in s:
                return True
            s.add(nums[j])
        
        return False