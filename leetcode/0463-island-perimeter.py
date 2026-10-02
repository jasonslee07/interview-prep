"""
Problem:
given a grid where 1 represents land and 0 represents water
return the total perimeter of the island
there is guaranteed to be one island

Notes:
- we can just iterate every ever cell, and for all land cells, if a neighbor cell is water 
  or out of bounds, then we know it must be part of the perimeter

Time complexity: O(n*m) where n is # of rows and m is # of cols
Auxiliary space: O(1)
"""

class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        
        res = 0

        for row in range(len(grid)):

            for col in range(len(grid[row])):

                # check all 4 sides
                if grid[row][col] == 1:
                    if row + 1 >= len(grid) or grid[row + 1][col] == 0:
                        res += 1
                    if col + 1 >= len(grid[row]) or grid[row][col + 1] == 0:
                        res += 1
                    if row - 1 < 0 or grid[row - 1][col] == 0:
                        res += 1
                    if col - 1 < 0 or grid[row][col - 1] == 0:
                        res += 1
        
        return res