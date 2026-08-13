"""
Problem:
given a partially filled sudoku board, determine if at that state, it is valid
note that technically a sudoku board may not be truly valid because of future contradictions
but this problem only cares about immediate validation

Note:
- check rows, then check cols, then check grids
- can also do this in one pass by using 3 sets but technically this solution is the same time complexity
- also if it's assumed that board will always be a 9x9, then technically the time complexity and auxiliary space is O(1)

Time complexity: O(n^2) where n is the length of board 
Auxiliary space: O(n) where n is the length of board
"""

from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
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
        for i in range(0, len(board), 3):

            for j in range(0, len(board[0]), 3):

                s = set()

                for row in range(i, i + 3):

                    for col in range(j, j + 3):

                        if board[row][col] != ".":
                            if board[row][col] in s:
                                return False
                            s.add(board[row][col])
        
        return True