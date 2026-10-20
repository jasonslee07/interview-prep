"""
Problem:
return the max depth of the binary tree (the height + 1)

Notes:
- at each recursive call, we will process the current node by adding 1 and then add to it
  the max of the max depth of the left subtree and max depth of the right subtree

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
    def maxDepth(self, root: TreeNode | None) -> int:

        if not root:
            return 0
        
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))