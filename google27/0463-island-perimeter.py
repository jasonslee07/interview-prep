"""
Problem:
given a grid where 1 represents land and 0 represent water, return the perimeter
of the island

Notes:
- we cna just iterate over the grid and whenever we get to a land spot, we check all 4 neighbors
  to see if any of it is either water or out of bounds
    - if it is one of those 2 things, then that edge must contribute a piece of the perimeter

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(1)
"""

class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        
        res = 0
        
        for row in range(len(grid)):

            for col in range(len(grid[row])):

                if grid[row][col] == 1:

                    # check all 4 sides
                    if row + 1 == len(grid) or grid[row + 1][col] == 0:
                        res += 1
                    if row - 1 < 0 or grid[row - 1][col] == 0:
                        res += 1
                    if col + 1 == len(grid[0]) or grid[row][col + 1] == 0:
                        res += 1
                    if col - 1 < 0 or grid[row][col - 1] == 0:
                        res += 1
        
        return res