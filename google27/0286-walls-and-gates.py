"""
Problem:
we are given some gates, walls, and rooms
for each room we want to determine the shortest distance to a gate

Notes:
- perform BFS on the gates
- first add all the gates to the queue
- we update the frontier every "batch"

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
                    q.append((row, col))

        frontier = 0
        while q:
            
            size = len(q)
            frontier += 1

            for _ in range(size):

                (row, col) = q.popleft()

                # check all neighbors

                if row + 1 < len(rooms) and rooms[row + 1][col] == 2147483647:
                    q.append((row + 1, col))
                    rooms[row + 1][col] = frontier
                if row - 1 >= 0 and rooms[row - 1][col] == 2147483647:
                    q.append((row - 1, col))
                    rooms[row - 1][col] = frontier
                if col + 1 < len(rooms[0]) and rooms[row][col + 1] == 2147483647:
                    q.append((row, col + 1))
                    rooms[row][col + 1] = frontier
                if col - 1 >= 0 and rooms[row][col - 1] == 2147483647:
                    q.append((row, col - 1))
                    rooms[row][col - 1] = frontier