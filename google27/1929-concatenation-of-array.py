"""
Problem:
given a list of nums, return a array that is nums concatenated with itself
E.g. nums = [1,2,3] -> ans = [1,2,3,1,2,3]

Note:
- just have two loops adding each element to ans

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