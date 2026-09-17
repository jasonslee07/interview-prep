"""
Problem:
given an array of heights that represent some walls of a container, return the max
amount of water a container can hold

Notes:
- we use two pointers
- notice that we always want to move the pointer that is currently the less of the two, because
it could potentionally be higher

Time complexity: O(n) where n is the length of heights
Auxiliary space: O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:


        i = 0
        j = len(height) - 1
        res = 0

        while i < j:


            res = max(res, min(height[i], height[j]) * (j - i))

            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        
        return res