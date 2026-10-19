"""
Problem:
return the inorder traversal of the tree

Notes:
- process left subtree, then the current val, then the right subtree

Time complexity: O(n) where n is the size of the tree
Auxiliary space: O(n) where n is the size of the tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        res = []
        def inorder(cur: TreeNode):
            if not cur:
                return
            inorder(cur.left)
            res.append(cur.val)
            inorder(cur.right)
        inorder(root)
        return res