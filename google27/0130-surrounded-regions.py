"""
Problem:
we are given a grid of "X" and "O"
a surrounded region is a region of "O"s that's completely surrounded by "X"s
turn all surrounded regions to "X"

Notes:
- BFS on the perimeter
- so we add all perimeter cells thats "O" to the queue and visited set
- then afterwards, we go thorugh the enter board and for each "O" that is not in the visited set
  it must mean that there's no path to the border => it's completely surrounded by "X"

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

import deque
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        ROWS = len(board)
        COLS = len(board[0])

        q = deque()
        v = set()

        for row in range(ROWS):

            if board[row][0] == "O":
                q.append((row, 0))
                v.add((row, 0))
            if board[row][COLS - 1] == "O":
                q.append((row, COLS - 1))
                v.add((row, COLS - 1))
        
        for col in range(1, COLS - 1):

            if board[0][col] == "O":
                q.append((0, col))
                v.add((0, col))
            if board[ROWS - 1][col] == "O":
                q.append((ROWS - 1, col))
                v.add((ROWS - 1, col))

        while q:

            (row, col) = q.popleft()

            if row + 1 < len(board) and board[row + 1][col] == "O" and (row + 1, col) not in v:
                q.append((row + 1, col))
                v.add((row + 1, col))
            if row - 1 >= 0 and board[row - 1][col] == "O" and (row - 1, col) not in v:
                q.append((row - 1, col))
                v.add((row - 1, col))
            if col + 1 < len(board[0]) and board[row][col + 1] == "O" and (row, col + 1) not in v:
                q.append((row, col + 1))
                v.add((row, col + 1))
            if col - 1 >= 0 and board[row][col - 1] == "O" and (row, col - 1) not in v:
                q.append((row, col - 1))
                v.add((row, col - 1))

        for row in range(ROWS):
            for col in range(COLS):

                if board[row][col] == "O" and (row, col) not in v:
                    board[row][col] = "X"