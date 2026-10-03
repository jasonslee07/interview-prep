"""
Problem:
given a grid of 1s and 0s where 1 represents land and 0s represent water, calculate the max area
of an island

Notes:
- we can just iterate over every cell and perform dfs on it if it has not been visited already  
  and if its land
- we can keep track of the current area and max area pretty easily
    - just add 1 to the max area everytime in the dfs

Time complexity: O(n*m) where n is # of rows and m is # of cols
Auxiliary space: O(n*m) where n is # of rows and m is # of cols
"""

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        

        v = set()
        res = 0
        area = 0
        def dfs(row, col):
            nonlocal area
            area += 1
            v.add((row, col))

            # check all 4 directions
            if row + 1 < len(grid) and grid[row + 1][col] == 1 and (row + 1, col) not in v:
                dfs(row + 1, col)
            if col + 1 < len(grid[row]) and grid[row][col + 1] == 1 and (row, col + 1) not in v:
                dfs(row, col + 1)
            if row - 1 >= 0 and grid[row - 1][col] == 1 and (row - 1, col) not in v:
                dfs(row - 1, col)
            if col - 1 >= 0 and grid[row][col - 1] == 1 and (row, col - 1) not in v:
                dfs(row, col - 1)

            
        # print(dfs(2, 1, 0))

        for row in range(len(grid)):

            for col in range(len(grid[row])):

                if grid[row][col] == 1 and (row, col) not in v:
                    dfs(row,col)
                    res = max(res, area)
                    area = 0

        return res