"""
Problem:
given a board of characters, return true if there is a path on the board that represents word
a path can only go up, down, left, and right

Notes:
- we caa use a backtracking approach
- we will have a visited set so we don't have infinite cycles
- we check if we reached the end of the word (i == len(word)) in which case we return true
- if we're out of bounds or the current spot does not equal the letter we want, then we return false
- we then add the current spot to our visited set and recurse on all 4 directions

Time complexity: O(n^2 * 4^m) where n is the # of elements in the board and m is the size of word
Auxiliary space: O(m) where m is the size of word
"""


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:

        visited = set()
        # found = False
        def backtrack(row, col, i):

            if i == len(word):
                return True
            if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or board[row][col] != word[i] or (row,col) in visited:
                return False

            # checking all directions
            visited.add((row,col))

            res = (backtrack(row + 1, col, i + 1) or 
                backtrack(row, col + 1, i + 1) or
                backtrack(row - 1, col, i + 1) or
                backtrack(row, col - 1, i + 1))

            visited.remove((row,col))
            
            return res

        for row in range(len(board)):
            for col in range(len(board[row])):
                if backtrack(row,col,0):
                    return True

        return False