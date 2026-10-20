"""
Problem:
remove leaf nodes with given target
if a node becomes a leaf because of deletions of child and that node is target, then also delete that

Notes:
- use POSTORDER not preorder traversal. Because we want to go down as far as possible and then process nodes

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
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:
        

        if not root:
            return None
        
        root.left = self.removeLeafNodes(root.left, target)
        root.right = self.removeLeafNodes(root.right, target)
        if not root.left and not root.right and root.val == target:
            return None
        return root