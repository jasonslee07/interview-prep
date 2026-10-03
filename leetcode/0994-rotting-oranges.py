"""
Problem:
given a grid where 2 represents a rotten orange, 1 represents a fresh organge, and 0 represents empty
space, return how many minutes until all oranges are rotten (-1 if not possible)
any fresh orange adjacent to a rotten orange will become rotten 

Notes:
- we can use bfs
- add all starting rotten oranges to the queue and then run bfs
- we mark the grid as 2 when we visit it

Time complexity: O(n*m) where n is # of rows and m is # of cols
Auxiliary space: O(n*m) where n is # of rows and m is # of cols
"""

import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        minutes = 0

        def bfs(starting):

            q = deque()

            for (row, col) in starting:
                q.append((row,col))
    
            nonlocal minutes

            while q:

                size = len(q)
                minutes += 1

                for _ in range(size):

                    (row, col) = q.popleft()

                     # check all directions
                    if row + 1 < len(grid) and grid[row + 1][col] == 1:
                        grid[row + 1][col] = 2
                        q.append((row + 1, col))
                    if col + 1 < len(grid[row]) and grid[row][col + 1] == 1:
                        grid[row][col + 1] = 2
                        q.append((row, col + 1))
                    if row - 1 >= 0 and grid[row - 1][col] == 1:
                        grid[row - 1][col] = 2
                        q.append((row - 1, col))
                    if col - 1 >= 0 and grid[row][col - 1] == 1:
                        grid[row][col - 1] = 2
                        q.append((row, col - 1))
                    
        starting = []
        for row in range(len(grid)):
            for col in range(len(grid[row])):

                if grid[row][col] == 2:
                    starting.append((row,col))
        bfs(starting)
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    return -1
        return minutes - 1 if minutes > 0 else 0