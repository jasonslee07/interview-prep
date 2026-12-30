"""
Problem:
given a list of heights: h1, h2,...,hn where hi is the height of the bar at i
and the width of each bar is 1, determine the size of the largest rectangle

e.g. Input: heights = [2,1,5,6,2,3]
Output: 10

Notes:
- we can have a monotonically increasing stack that stores the tuple (index, height)
- the idea is that we traverse the heights array and at each height, we see if it's smaller than the top of stack height
  if it is smaller, that means the top of stack bar cannot be extended right any further, so we pop from the stack
  we keep popping as long as this condition is met
  we then add this current height to the stack, but for the index, we add the index of the point we extended to the left
- at the end, we might still have stuff left in our stack which means these bars could be extended all the way to the end
  so we should check all these too

Time complexity: O(n) where n is the size of heights
Auxiliary space: O(n) where n is the size of heights
"""

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        

        stck = [] # tuple of (index, height)
        res = 0

        for i in range(len(heights)):
            
            index = i

            while stck and heights[i] < stck[-1][1]:
                (index, height) = stck.pop()
                res = max(res, height * (i - index))
            
            stck.append((index, heights[i]))

        while stck:
            (index, height) = stck.pop()
            res = max(res, height * (len(heights) - index))
        return res