"""
Problem:
given a grid of 1s and 0s, where 1 represents land and 0s represents water, we want to return
the number of islands in the grid

Notes:
- we can traverse through the entire grid and at each spot we will run dfs on it
- when we run dfs, we will be marking spots as visited
- so when we traverse through the grid, we will only run dfs on a spot if it has not been visited
- everytime we run dfs, we found an island so we increment it

Time complexity: O(nm) where n is # of rows and m is # of cols
Auxiliary space: O(nm) where n is # of rows and m is # of cols
"""

import List
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        v = set()

        def dfs(row, col):

            v.add((row, col))
            
            # check all 4 directions
            if row + 1 < len(grid) and grid[row + 1][col] == "1" and (row + 1, col) not in v:
                dfs(row + 1, col)
            if row - 1 >= 0 and grid[row - 1][col] == "1" and (row - 1, col) not in v:
                dfs(row - 1, col)
            if col + 1 < len(grid[row]) and grid[row][col + 1] == "1" and (row, col + 1) not in v:
                dfs(row, col + 1)
            if col - 1 >= 0 and grid[row][col - 1] == "1" and (row, col - 1) not in v:
                dfs(row, col - 1)

        islands = 0
        for row in range(len(grid)):

            for col in range(len(grid[row])):

                if grid[row][col] == "1" and (row, col) not in v:
                    islands += 1
                    dfs(row, col)
    
        return islands