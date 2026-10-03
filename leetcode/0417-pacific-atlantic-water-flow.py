"""
Problem:
we are given an island of heights where height[i][j] represents the height at that point
its raining a lot so water cna flow from greater heights to lower or equal heights
On the top and left sides is the pacific ocean and on the bottom and right sides is the atlantic ocean
return all the positions where water can reach both the pacific and atlantic ocean

Notes:
- notice that we can perform dfs on only the borders
- we will perform 2 dfs, one for pacific and one for atlantic
- we then check to see which positions are in both pacific and atlantic which indicates
  that position was able to reach both the pacific and atlantic
- since we are going backwards, we will check if the neighboring height is greater than or equal
  to the current height

Time complexity: O(n*m) where n is # of rows and m is # of cols
Auxiliary space: O(n*m) where n is # of rows and m is # of cols
"""

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        
        pacific = set()

        def dfs(row, col):

            pacific.add((row,col))

            # check all directions

            if row + 1 < len(heights) and heights[row + 1][col] >= heights[row][col] and (row + 1, col) not in pacific:
                dfs(row + 1, col)
            if col + 1 < len(heights[row]) and heights[row][col + 1] >= heights[row][col] and (row, col + 1) not in pacific:
                dfs(row, col + 1)
            if row - 1 >= 0 and heights[row - 1][col] >= heights[row][col] and (row - 1, col) not in pacific:
                dfs(row - 1, col)
            if col - 1 >= 0 and heights[row][col - 1] >= heights[row][col] and (row, col - 1) not in pacific:
                dfs(row, col - 1)
        
        for col in range(len(heights[0])):
            pacific.add((0, col))
            dfs(0, col)
        for row in range(1, len(heights)):
            pacific.add((row, 0))
            dfs(row, 0)
        

        atlantic = set()

        def dfs(row, col):

            atlantic.add((row,col))

            # check all directions

            if row + 1 < len(heights) and heights[row + 1][col] >= heights[row][col] and (row + 1, col) not in atlantic:
                dfs(row + 1, col)
            if col + 1 < len(heights[row]) and heights[row][col + 1] >= heights[row][col] and (row, col + 1) not in atlantic:
                dfs(row, col + 1)
            if row - 1 >= 0 and heights[row - 1][col] >= heights[row][col] and (row - 1, col) not in atlantic:
                dfs(row - 1, col)
            if col - 1 >= 0 and heights[row][col - 1] >= heights[row][col] and (row, col - 1) not in atlantic:
                dfs(row, col - 1)
        
        for col in range(len(heights[-1])):
            atlantic.add((len(heights) - 1, col))
            dfs(len(heights) - 1, col)
        for row in range(len(heights) - 1):
            atlantic.add((row, len(heights[row]) - 1))
            dfs(row, len(heights[row]) - 1)

        res = []

        for (row, col) in pacific:

            if (row, col) in atlantic:
                res.append([row, col])
        
        return res