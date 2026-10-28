"""
Problem:
Given an array nums, you want to return an ans array where it's just
the concatenation of nums 
so nums + nums

Notes:
- just add nums to ans twice

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = []

        for num in nums:
            ans.append(num)
        for num in nums:
            ans.append(num)
        
        return ans