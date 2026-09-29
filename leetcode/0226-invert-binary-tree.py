"""
Problem:
given root of binary tree, invert the tree so that for every node, the left subtree
and right subtree are swapped

Notes:
- we first swap the left and right subtree, and then we invert the left subtree and then
  invert the right subtree
- notice that when we are swapping, we are swapping the ENTIRE left and right subtrees, not just
  the values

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
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        

        def invert(cur: TreeNode | None):

            if not cur:
                return None

            tmp = cur.left
            cur.left = cur.right
            cur.right = tmp

            invert(cur.left)
            invert(cur.right)


        invert(root)
        return root