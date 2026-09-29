"""
Problem:
given the roots of two binary trees, return true if the entire trees are equal

Notes:
- for each recursive step, we want the left subtrees to be equal and we want the right
  subtrees to be equal
- note that if at a certain node, if one node exists for one tree and the other one doesn't exist
  then they are not the same

Time complexity: O(n + m) where n is the # of nodes in p and m is the # of nodes in q
Auxiliary space: O(n + m) where n is the # of nodes in p and m is the # of nodes in q
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        
        if (not p and not q):
            return True
        if (not p and q) or (p and not q):
            return False
        if p.val != q.val:
            return False

        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)