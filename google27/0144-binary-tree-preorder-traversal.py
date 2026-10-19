"""
Problem:
return the preorder traversal of tree

Notes:
- process current node, then recursively explore left subtree then recursively explore right subtree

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
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        res = []

        def preorder(cur: TreeNode):

            if not cur:
                return

            res.append(cur.val)
            preorder(cur.left)
            preorder(cur.right)
        preorder(root)
        return res