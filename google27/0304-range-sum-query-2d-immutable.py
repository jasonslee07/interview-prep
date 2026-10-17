"""
Problem:
return the sum of all elements in the square formed by the diagonals of 
[row1][col1] and [row2][col2] in matrix

Notes:
- we can create a prefix matrix where each element represents the sum of that square from the top
  left corner to that element
- to calculate this its just adding the prefix of the element above and element to the left
- but when we do this we are overcounting the element to the topleft so we have to subtract it
- use a dummy row and col initialized to 0 to handle annoying edge cases

Time complexity:
- init: O(n*m) where n is the # of rows and m is the # of cols
- sumRegion: O(1)

Auxiliary space: O(n*m) where n is the # of rows and m is the # of cols
"""

class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        self.prefix = [[0 for _ in range(len(matrix[0]) + 1)] for _ in range(len(matrix) + 1)]

        for row in range(1, len(self.prefix)):

            for col in range(1, len(self.prefix[0])):

                self.prefix[row][col] = self.prefix[row - 1][col] + self.prefix[row][col - 1] + matrix[row - 1][col - 1] - self.prefix[row - 1][col - 1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:

        row1 += 1
        col1 += 1
        row2 += 1
        col2 += 1
        return self.prefix[row2][col2] - self.prefix[row2][col1 - 1] - self.prefix[row1 - 1][col2] + self.prefix[row1 - 1][col1 - 1]
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)