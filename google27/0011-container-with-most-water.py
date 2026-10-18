"""
Problem:
given list of heights where each element represents the height of a wall
return the largest area water can be trapped in formed by two walls

Notes:
- use two pointers
- move the pointer that has the lower height
    - why? because let's say we fix that lower height, and we move around the other pointer
      notice how the area will never be larger. So we can eliminate all those possibilities

Time complexity: O(n) where n is the size of heights
Auxiliary space: O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        res = 0

        i = 0
        j = len(height) - 1

        while i < j:

            area = (j - i) * min(height[i], height[j])
            res = max(res, area)

            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        
        return res