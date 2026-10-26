"""
Problem:
given a grid where the right and top is next to the pacific ocean
and the left and bottom is next to the atlantic ocean
each cell represents the height
water can flow to a neighboring cell if that neighboring cell has a height less than or equal
we want to return all cells where water can flow to both the pacific ocean and atlantic ocean

Notes:
- BFS on all the boundary cells of pacific ocean and get that visited set
- BFS on all the boundary cells of the atlantic ocean and get that visited set
- all cells in BOTH sets is valid
- note that since we're going backwards, we want to add neighbors whose height is greater than
  or equal to

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

import deque
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        
        def bfs(starting: list[int]):
            
            v = set()
            q = deque()

            for (row, col) in starting:
                v.add((row, col))
                q.append((row, col))
            

            while q:
                (row, col) = q.popleft()

                curH = heights[row][col]

                if row + 1 < len(heights) and heights[row + 1][col] >= curH and (row + 1, col) not in v:
                    q.append((row + 1, col))
                    v.add((row + 1, col))
                if row - 1 >= 0 and heights[row - 1][col] >= curH and (row - 1, col) not in v:
                    q.append((row - 1, col))
                    v.add((row - 1, col))
                if col + 1 < len(heights[0]) and heights[row][col + 1] >= curH and (row, col + 1) not in v:
                    q.append((row, col + 1))
                    v.add((row, col + 1))
                if col - 1 >= 0 and heights[row][col - 1] >= curH and (row, col - 1) not in v:
                    q.append((row, col - 1))
                    v.add((row, col - 1))
            
            return v
        
        starting = []
        for row in range(len(heights)):
            starting.append((row, 0))
        for col in range(1, len(heights[0])):
            starting.append((0, col))
        
        pacific = bfs(starting)

        starting = []
        for row in range(len(heights)):
            starting.append((row, len(heights[0]) - 1))
        for col in range(len(heights[0]) - 1):
            starting.append((len(heights) - 1, col))
        
        
        atlantic = bfs(starting)

        res = []
        for (row, col) in pacific:
            if (row, col) in atlantic:
                res.append([row, col])
        
        return res