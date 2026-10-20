"""
Problem:
given a binary tree, return the # of good nodes
a good node is a node where there are no nodes with a value greater than it from the path to root

Notes:
- we can just dfs over the tree while keeping track of the max val so far
- at each step, we compare the cur val with the max val
- if its greater or equal to maxval then we know its a good node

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
    def goodNodes(self, root: TreeNode) -> int:
        

        def dfs(cur: TreeNode, maxVal):

            if not cur:
                return 0

            return (1 if cur.val >= maxVal else 0) + dfs(cur.left, max(cur.val, maxVal)) + dfs(cur.right, max(cur.val, maxVal))
        
        return dfs(root, root.val)