"""
Problem:
given a list of heights where each element represents a bar height
return the maximum rectangle that is formed from all the bars

Notes:
- think about each bar whether its able to extend to the right or not
- if the current bar is greater than the previous bar, then the previous bar is able to extend
- however, if the current bar is less, then the previous bar cannot be extended anymore so we
  can therefore calculate the max area of the previous bar
- we will use a stack to store the height of each bar as well as the index
- when popping from the stack, we will determine the height of that popped rectangle which is just
  the height * the width (the index of that popped bar up to the current index)
- when adding to the stack, the index will be however far left the current bar can go
- at the end, we may have some values left in the stack which represents the bars that were
  able to extend all the way right to the end
- so we need to also check those too
- this problem hardddd

Time complexity: O(n) where n is the length of heights
Auxiliary space: O(n) where n is the length of heights
"""

import List
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:


        # will contain tuples of (height, index)
        stck = [(heights[0], 0)]
        res = 0

        for i in range(1, len(heights)):

            j = i
            while stck and heights[i] < stck[-1][0]:

                bar = stck.pop()
                res = max(res, bar[0] * (i - bar[1]))
                j = bar[1]

            stck.append((heights[i], j))

        
        while stck:
            bar = stck.pop()
            res = max(res, bar[0] * (len(heights) - bar[1]))
        
        return res