"""
Problem:
given a sorted matrix return true if target is found

Notes:
- we can do two binary searches, first one to find the correct row and then another one
  to search that row
- after we're searching the rows, notice how l is the smallest integer greater than our target
  and r is the largest integer smaller than our target
- we want r
- so then we have row=r

Time complexity: O(lgn + lgnm) where n is the # of rows and m is the # of cols
Auxiliary space: O(1) 
"""

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        

        # first find the row

        l = 0
        r = len(matrix) - 1

        while l <= r:

            mid = (l + r) // 2

            if target > matrix[mid][0]:
                l = mid + 1
            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                return True
        
        # we want the largest integer smaller than target, so this is r

        row = r
        l = 0
        r = len(matrix[0]) - 1
        
        while l <= r:

            mid = (l + r) // 2

            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1
            else:
                return True

        return False