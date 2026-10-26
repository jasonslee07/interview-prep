"""
Problem:
given a grid of blank spots, fresh oranges, and rotton oranges, return the number
of minutes it takes for all oranges to become rotton
all adjacent nodes of a rotton neighbor become rotton after each minute

Notes:
- BFS
- add all the initial rotton oranges to the queue
- at the end we need to check to see if there's any fresh oranges left (we can also
  optimize this by keeping track of a variable instead of rechecking the entire grid
  but ehhh)

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""
import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        

        q = deque()

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                
                if grid[row][col] == 2:
                    q.append((row, col))

        minutes = 0

        while q:

            size = len(q)
            minutes += 1

            for _ in range(size):

                (row, col) = q.popleft()

                if row + 1 < len(grid) and grid[row + 1][col] == 1:
                    q.append((row + 1, col))
                    grid[row + 1][col] = 2
                if row - 1 >= 0 and grid[row - 1][col] == 1:
                    q.append((row - 1, col))
                    grid[row - 1][col] = 2
                if col + 1 < len(grid[0]) and grid[row][col + 1] == 1:
                    q.append((row, col + 1))
                    grid[row][col + 1] = 2
                if col - 1 >= 0 and grid[row][col - 1] == 1:
                    q.append((row, col - 1))
                    grid[row][col - 1] = 2
            
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 1:
                    return -1
            
        return minutes - 1 if minutes != 0 else 0