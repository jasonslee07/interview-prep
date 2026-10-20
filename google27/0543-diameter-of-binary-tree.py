"""
Problem:
return the diameter of the tree which is the longest path from one node to another

Notes:
- we will just calculate the height of the tree but at each
  step we will determine the diameter of that subtree which is just the height of
  left subtree + height of right subtree

Time complexity: O(n) where n is the size of the tree
Auxiliary space: O(h) where h is the size of the tree
""" 

import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        res = 0

        def height(cur: TreeNode):

            if not cur:
                return 0

            leftHeight = height(cur.left)
            rightHeight = height(cur.right)

            nonlocal res
            res = max(res, leftHeight + rightHeight)
            return 1 + max(leftHeight, rightHeight)
        
        height(root)
        return res