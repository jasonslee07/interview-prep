"""
Problem:
determine if a sudoku board is valid in its current state 
you don't have to worry about "impossible" sudoku boards

Notes:
- just use a hashset and check all rows, then all cols, then all squares

Time complexity: O(1)
Auxiliary space: O(1)
"""

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        
        

        # first check the rows
        for row in range(len(board)):
            
            s = set()

            for col in range(len(board[0])):

                if board[row][col] != ".":
                    
                    if board[row][col] in s:
                        return False
                    s.add(board[row][col])

        # check cols
        for col in range(len(board[0])):

            s = set()
            for row in range(len(board)):

                if board[row][col] != ".":
                    
                    if board[row][col] in s:
                        return False
                    s.add(board[row][col])

        # check squares

        for row in range(0, len(board), 3):

            for col in range(0, len(board[0]), 3):
                
                s = set()

                for r in range(row, row + 3):

                    for c in range(col, col + 3):

                        if board[r][c] != ".":
                    
                            if board[r][c] in s:
                                return False
                            s.add(board[r][c])
        return True