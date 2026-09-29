"""
Problem:
given the root of a binary tree, determine if it is balanced
balanced means that for any node, the left and right subtrees have heights that differ no more than 1

Notes:
- we can just calculate the height and at the same time, keep track if the left and right heights
  are balanced
- use nonlocal inside the helper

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
    def isBalanced(self, root: TreeNode | None) -> bool:
        
        balanced = True
        def height(cur: TreeNode | None):

            if not cur:
                return 0

            lHeight = height(cur.left)
            rHeight = height(cur.right)

            nonlocal balanced
            balanced = balanced and (abs(lHeight - rHeight) <= 1)

            return 1 + max(lHeight, rHeight)
        
        height(root)

        return balanced