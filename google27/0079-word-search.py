"""
Problem:
given a board of letters, determine if word is in the board
we can either go up, down, left, right

Notes:
- this is a backtracking problem (but can also be viewed like a graph)
- perform dfs on every position
- check all the neighbors to see whether the next letter in word is matching that position
- remember that we have to undo our work of adding to the set

Time complexity: O(n*m*4^len(word)) where n is the # of rows and m is the # of cols
Auxiliary space: O(len(word))
"""

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        
        res = False
        v = set()

        def dfs(row, col, i):

            v.add((row,col))

            if i == len(word) - 1:
                nonlocal res
                res = True
                return

            if row + 1 < len(board) and board[row + 1][col] == word[i + 1] and (row + 1, col) not in v:
                dfs(row + 1, col, i + 1)
            if row - 1 >= 0 and board[row - 1][col] == word[i + 1] and (row - 1, col) not in v:
                dfs(row - 1, col, i + 1)
            if col + 1 < len(board[0]) and board[row][col + 1] == word[i + 1] and (row, col + 1) not in v:
                dfs(row, col + 1, i + 1)
            if col - 1 >= 0 and board[row][col - 1] == word[i + 1] and (row, col - 1) not in v:
                dfs(row, col - 1, i + 1)

            v.remove((row, col))
        
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == word[0]:
                    dfs(r, c, 0)
                    if res:
                        return True
        return False