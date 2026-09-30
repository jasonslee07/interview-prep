"""
Problem:
given a binary tree, delete all LEAF values that match our target

Notes:
- make sure to READ the question
- we just recursively go down to the leaf
- once we reach leaf, if it is our target, then we return None
- if it isn't our target, then we just return that node since nothing changes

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
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:
        

        if not root:
            return None
        
        if root.left:
            root.left = self.removeLeafNodes(root.left, target)
        if root.right:
            root.right = self.removeLeafNodes(root.right, target)
        
        if not root.left and not root.right and root.val == target:
            return None
        
        return root