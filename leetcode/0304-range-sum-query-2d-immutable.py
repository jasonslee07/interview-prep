"""
Problem:
be able to calculate the submatrix sum of a matrix in constant time

Notes:
- prefix sums, so kinda dp
- I did postfix sums since it was more intuitive to me, but prefix sums would work too
- Make sure you're not overcounting when calculating the sum of a submatrix, so subtract the bottom right corner if it exists
- make sure you know how to initialize a matrix of size n*m with 0s in python, I always forget the syntax
- a smart trick I can do next time is to initialize the postfix matrix with an extra row and column of 0s so I don't have to check the edge cases

Time complexity: O(1) for sumRegion, O(n*m) for initialization where n is number of rows and m is number of columns
Auxiliary space: O(n*m) for intialization where n is number of rows and m is number of columns
"""

from typing import List

class NumMatrix:

	def __init__(self, matrix: List[List[int]]):
			
		self.postfix = [[0] * len(matrix[0]) for _ in range(len(matrix))]
		self.postfix[-1][-1] = matrix[-1][-1]

		for col in range(len(matrix[0]) - 2, -1, -1):
			self.postfix[-1][col] = matrix[-1][col] + self.postfix[-1][col + 1]

		for row in range(len(matrix) - 2, -1, -1):
				
			self.postfix[row][-1] = matrix[row][-1] + self.postfix[row + 1][-1]

			for col in range(len(matrix[0]) - 2, -1, -1):
					self.postfix[row][col] = matrix[row][col] + self.postfix[row + 1][col] + self.postfix[row][col + 1] - self.postfix[row + 1][col + 1]
	
		for row in self.postfix:

			print(row)
			print("\n")

	def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:

		res = self.postfix[row1][col1]
		if row2 + 1 < len(self.postfix):
			res -= self.postfix[row2 + 1][col1]
		if col2 + 1 < len(self.postfix[0]):
			res -= self.postfix[row1][col2 + 1]
		if row2 + 1 < len(self.postfix) and col2 + 1 < len(self.postfix[0]):
			res += self.postfix[row2 + 1][col2 + 1]
		
		return res