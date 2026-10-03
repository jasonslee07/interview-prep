"""
Problem:
given a grid where 0 represents a gate, -1 represents a wall, and INF (2147483647) represents
empty space, change the grid so that each empty space is filled with the distance to the closest gate

Notes:
- we can perform BFS on the gates
- so add all gates to the deque and then perform bfs
- notice how we have to update the minutes inside the if statements, not at the beginning
  after the pop

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

import deque
class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        
        q = deque()
        
        for row in range(len(rooms)):

            for col in range(len(rooms[row])):

                if rooms[row][col] == 0:
                    q.append((row,col))
        minutes = 0
        while q:

            size = len(q)
            minutes += 1

            for _ in range(size):

                (row, col) = q.popleft()

                # check all 4 directions
                if row + 1 < len(rooms) and rooms[row + 1][col] == 2147483647:
                    rooms[row + 1][col] = minutes
                    q.append((row + 1, col))
                if col + 1 < len(rooms[row]) and rooms[row][col + 1] == 2147483647:
                    rooms[row][col + 1] = minutes
                    q.append((row, col + 1))
                if row - 1 >= 0 and rooms[row - 1][col] == 2147483647:
                    rooms[row - 1][col] = minutes
                    q.append((row - 1, col))
                if col - 1 >= 0 and rooms[row][col - 1] == 2147483647:
                    rooms[row][col - 1] = minutes
                    q.append((row, col - 1))