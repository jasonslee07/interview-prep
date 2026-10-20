"""
Problem:
determine if the tree is a valid BST

Notes:
- for each node we need to make sure ALL nodes in the right subtree are greater
  and ALL nodes in the left subtree are smaller
- so we perform dfs on the tree and at each step we pass in the range of values the current
  node must be in
- when we go right, we have to update the min because everythign must be greater than that min
- when we go left, we have to update the max because everything must be less than that max

Time complexity: O(n) where n is the size of the tree
Auxiliary space: O(h) where h is the height of the tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        

        def dfs(cur, minVal, maxVal):

            if not cur:
                return True
            
            return minVal < cur.val < maxVal and dfs(cur.left, minVal, cur.val) and dfs(cur.right, cur.val, maxVal)
        
        return dfs(root, float("-inf"), float("inf"))