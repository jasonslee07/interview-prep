"""
Problem:
Given a matrix in ascending order
- this means that in each row, its sorted
- and also the rows are sorted, so each first element in a row is greater than the last element 
  in the prev row
return true if target is in it

Notes:
- perform one binary search to find the correct row
- then perform another binary search to search that row
- Note that at the end of our first binary search, l > r
    - this means that l is the smallest value thats too big
    - and r is the greatest value that's too small
    - we want to use r as the row to search
- now perform binary search on row r

Time complexity: O(lgn + lgm) where matrix is n*m
Auxiliary space: O(1)
"""

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        
        # first search for the correct row using binary search
        # once we find the correct row, search that row using binary search

        l = 0
        r = len(matrix) - 1
        while l <= r:

            m = (l + r) // 2

            # search a lower row
            if matrix[m][0] > target:
                r = m - 1
            elif matrix[m][0] < target:
                l = m + 1
            else:
                return True
        
        row = r

        l = 0
        r = len(matrix[row]) - 1

        while l <= r:

            m = (l + r) // 2

            # search the left half
            if matrix[row][m] > target:
                r = m - 1
            elif matrix[row][m] < target:
                l = m + 1
            else:
                return True
        
        return False