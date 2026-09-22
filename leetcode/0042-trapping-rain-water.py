"""
Problem:
given list of heights where heights[i] represent the wall height at each index, calculate
the amount of water that will be trapped
look at leetcode problem to get visual

Notes:
- each each position, the water height can be calculated as the 
  min(max height on left side, max height on right side) - current height
- use prefix and postfix arrays to get the max height on both left and right sides at each position
- two pointers can be used to get extra space to constant

Time complexity: O(n) where n is the length of heights
Auxiliary space: O(n) where n is the length of heights
"""

class Solution:
    def trap(self, height: list[int]) -> int:


        prefix = [0] * len(height)
        postfix = [0] * len(height)

        prefix[0] = height[0]
        postfix[-1] = height[-1]

        for i in range(1, len(height)):
            prefix[i] = max(prefix[i - 1], height[i])

        for i in range(len(height) - 2, -1, -1):
            postfix[i] = max(postfix[i + 1], height[i])

        res = 0

        for i in range(len(height)):
            res += max(min(prefix[i], postfix[i]) - height[i], 0)
        
        return res