"""
Problem:
given a grid where "1" is land and "0" is water, count the # of islands

Notes:
- we can just traverse through the entire grid, and for each cell
  that is land, we will perform DFS on it
    - when we perform DFS on it, we will mark that ENTIRE island as visited
      so if we ever visit a cell again in the future that is part of that island, we won't
      process it again

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        islands = 0
        v = set()

        def dfs(row, col):

            v.add((row, col))

            if row + 1 < len(grid) and grid[row + 1][col] == "1" and (row + 1, col) not in v:
                dfs(row + 1, col)
            if row - 1 >= 0 and grid[row - 1][col] == "1" and (row - 1, col) not in v:
                dfs(row - 1, col)
            if col + 1 < len(grid[0]) and grid[row][col + 1] == "1" and (row, col + 1) not in v:
                dfs(row, col + 1)
            if col - 1 >= 0 and grid[row][col - 1] == "1" and (row, col - 1) not in v:
                dfs(row, col - 1)
        
        for row in range(len(grid)):

            for col in range(len(grid[row])):

                if grid[row][col] == "1" and (row, col) not in v:
                    dfs(row, col)
                    islands += 1

        return islands