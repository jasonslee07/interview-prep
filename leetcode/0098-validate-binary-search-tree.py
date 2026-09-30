"""
Problem:
given the root of a binary tree, return true if its a BST and false otherwise

Notes
- remember that in a BST, for every node, ALL nodes in the left subtree must be larger and ALL
  nodes in the right subtree must be smaller. 
    - this means we cant just simply check the left and right child for every node
    - we must instead do DFS and keep track of the constraints
- we will keep track of the minVal (the lower bound) and maxVal (the upper bound)
    - when we go left, we have to update the upper bound since all values in that left subtree
      now must be smaller
    - when we go right, we have to update the lower bound since all values in that right subtree
      now must be larger

Time complexity: O(n) where n is the # of nodes
Auxiliary space: O(n) where n is the # of nodes
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        

        # for every node, all nodes in the left subtree must be smaller
        # and all nodes in the right subtree must be bigger

        def dfs(cur: TreeNode, minVal: int, maxVal: int):

            if not cur:
                return True
            if cur.val >= maxVal or cur.val <= minVal:
                return False

            return dfs(cur.left, minVal, cur.val) and dfs(cur.right, cur.val, maxVal)

        return dfs(root, float("-infinity"), float("infinity"))