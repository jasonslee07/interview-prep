"""
Problem:
given a grid where 1 is land and 0 is water, determine the max area
of an island

Notes:
- we can just dfs on every island
- so we traverse through the entire grid and when we get to a land, we will dfs on it
    - note that later on, we won't reprocess an island since we have a visited set
- for each island, calcualte the area of that and then we have a res to hold the max area

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        
        res = 0
        area = 0
        v = set()

        def dfs(r, c):

            v.add((r, c))
            nonlocal area
            area += 1

            if r + 1 < len(grid) and grid[r + 1][c] == 1 and (r + 1, c) not in v:
                dfs(r + 1, c)
            if r - 1 >= 0 and grid[r - 1][c] == 1 and (r - 1, c) not in v:
                dfs(r - 1, c)
            if c + 1 < len(grid[0]) and grid[r][c + 1] == 1 and (r, c + 1) not in v:
                dfs(r, c + 1)
            if c - 1 >= 0 and grid[r][c - 1] == 1 and (r, c - 1) not in v:
                dfs(r, c - 1)
        
        for row in range(len(grid)):

            for col in range(len(grid[row])):

                if grid[row][col] == 1 and (row, col) not in v:
                    dfs(row, col)
                    res = max(area, res)
                    area = 0
        
        return res