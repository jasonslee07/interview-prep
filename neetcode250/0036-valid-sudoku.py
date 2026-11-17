"""
Problem:
determine if a sudoku board is valid in ITS CURRENT STATE
we don't need to determine if a sudoku board is solveable 

Notes:
- we will maintain a hashset for each row
  and a hashset for each column and a hashset
  for each 3x3 square
- we will go through all elements and determine if that element is already in
  any of our hashsets (we check 3 hashsets at each iteration)

Time complexity: O(1)
Auxiliary space: O(1)
"""

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        
        rows = [set() for _ in range(len(board))]
        cols = [set() for _ in range(len(board[0]))]
        squares = [[set() for _ in range(3)] for _ in range(3)]

        for row in range(len(board)):

            for col in range(len(board[0])):
                
                if board[row][col] != ".":
                    if board[row][col] in rows[row] or board[row][col] in cols[col] or board[row][col] in squares[row // 3][col // 3]:
                        return False
                    rows[row].add(board[row][col])
                    cols[col].add(board[row][col])
                    squares[row // 3][col // 3].add(board[row][col])
        
        return True