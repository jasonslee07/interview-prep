"""
Problem:
return the postorder traversal of tree

Notes:
- recursively explore left subtree then recursively explore right subtree then process current node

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
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        res = []

        def postorder(cur: TreeNode):

            if not cur:
                return
            
            postorder(cur.left)
            postorder(cur.right)
            res.append(cur.val)
        postorder(root)
        return res