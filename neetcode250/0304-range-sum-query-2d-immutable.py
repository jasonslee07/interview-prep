"""
Problem:
given a matrix, we want to make queries on that matrix where we calculate the sum of all the elements
in the rectangle formed by the top left and bottom right corners

Notes:
- create a matrix that stores the prefix sums, so basically it'll store the sum of the rectangle where the top left
  is just the top left of the matrix and the bottom right is that element
- to handle edge cases, make this prefix matrix one size larger in both directions and initialize the left and top
  with all 0s
- the prefix sum is just the matrix element + the left of the prefix matrix + the above of the prefix matrix 
  but notice how we're overcounting a rectangle so we also have to subtract that once
- when querying, don't forget that we're overcounting so we have to handle that

Time complexity:
- init: O(n*m) where n is the # of rows and m is the # of cols
- sumRegion: O(1)

Auxiliary space:
- init: O(n*m) where n is the # of rows and m is the # of cols
- sumRegion: O(1)
"""

class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        self.prefix = [[0 for _ in range(len(matrix[0]) + 1)] for _ in range(len(matrix) + 1)]
        
        for row in range(1, len(self.prefix)):

            for col in range(1, len(self.prefix[0])):

                self.prefix[row][col] = matrix[row - 1][col - 1] + self.prefix[row - 1][col] + self.prefix[row][col - 1] - self.prefix[row - 1][col - 1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:

        row1 += 1
        col1 += 1
        row2 += 1
        col2 += 1

        return self.prefix[row2][col2] - self.prefix[row2][col1 - 1] - self.prefix[row1 - 1][col2] + self.prefix[row1 - 1][col1 - 1]

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)