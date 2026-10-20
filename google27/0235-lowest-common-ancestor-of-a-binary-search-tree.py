"""
Problem:
determine the lowest common ancestor of p and q in the binary SEARCH tree

Notes:
- since this is a BST, we know the lowest common ancestor value will fall between
  min(p.val, q.val) <= ancestor val <= max(p.val, q.val)

Time complexity: O(h) where h is the height of the tree
Auxiliary space: O(1)
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        cur = root
        left = min(p.val, q.val)
        right = max(p.val, q.val)

        while cur:

            if cur.val > right:
                cur = cur.left
            elif cur.val < left:
                cur = cur.right
            else:
                return cur