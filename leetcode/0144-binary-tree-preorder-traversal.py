"""
Problem:
given the root of a binary tree, return the preorder traversal

Notes:
- notice that preorder traversal is adding the cur node, and then going left as far as possible
  and once you cant anymore then we pop back up and go to right subtree
- iterative solution uses a stack which kinda represents the call stack of the recursive solution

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
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        if not root:
            return []

        return [root.val] + self.preorderTraversal(root.left) + self.preorderTraversal(root.right)


class SolutionIterative:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        res = []
        stck = []
        cur = root

        while stck or cur:

            if cur:
                res.append(cur.val)
                stck.append(cur.right)
                cur = cur.left
            else:
                cur = stck.pop()


        return res
