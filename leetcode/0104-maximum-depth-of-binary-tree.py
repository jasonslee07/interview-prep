"""
Problem:
given root of binary tree, return the max depth

Notes:
- just add one to the max of maxDepth of left subtree and right subtree
- there's also iterative DFS and BFS solutions to this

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
    def maxDepth(self, root: TreeNode | None) -> int:
        

        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))