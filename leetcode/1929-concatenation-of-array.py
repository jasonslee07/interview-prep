"""
Problem:
Given an array nums, return a new array where first half is nums and second half is nums

Notes:
- plz be an interview question
- I'm pretty sure this can also be solved in place but the problem asks for a new array so...

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1) where n is the length of nums
"""

from typing import List

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        ans = []

        for num in nums:
            ans.append(num)

        for num in nums:
            ans.append(num)

        return ans