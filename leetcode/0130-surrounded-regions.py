"""
Problem:
you are given a board with "X" and "O"s, any region of "O"s that does not have a path to the 
border should be turned to "X"

Notes:
- we can run dfs on all the "O"s on the border
- we can then traverse through the entire grid and any position that's a "O" but isn't in the 
  visited set means that there is no path from there to the border, therefore we turn it to "X"

Time complexity: O(n*m) where n is the # of rows and m is the # of cols
Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        
        v = set()


        def dfs(row, col):

            v.add((row, col))

            if row + 1 < len(board) and board[row + 1][col] == "O" and (row + 1, col) not in v:
                dfs(row + 1, col)
            if col + 1 < len(board[row]) and board[row][col + 1] == "O" and (row, col + 1) not in v:
                dfs(row, col + 1)
            if row - 1 >= 0 and board[row - 1][col] == "O" and (row - 1, col) not in v:
                dfs(row - 1, col)
            if col - 1 >= 0 and board[row][col - 1] == "O" and (row, col - 1) not in v:
                dfs(row, col - 1)
            
        for col in range(len(board[0])):
            
            if board[0][col] == "O" and (0, col) not in v:
                dfs(0, col)
            if board[-1][col] == "O" and (len(board) - 1, col) not in v:
                dfs(len(board) - 1, col)


        for row in range(1, len(board) - 1):

            if board[row][0] == "O" and (row, 0) not in v:
                dfs(row, 0)
            if board[row][-1] == "O" and (row, len(board[row]) - 1) not in v:
                dfs(row, len(board[row]) - 1)
        

        for row in range(len(board)):

            for col in range(len(board[row])):

                if board[row][col] == "O" and (row, col) not in v:
                    board[row][col] = "X"