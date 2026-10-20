"""
Problem:
given the root of two trees, determine if they are the same

Notes:
- we can just do a DFS over both trees and at each step we will see
    - if one of the nodes is none but the other isn't then the tree isn't structurally the same
    - if both nodes are none then the tree is the same
    - both values of the nodes have to be the same if both nodes exist

Time complexity: O(p + q) where p is the size of the first tree and q is the size of the second tree
Auxiliary space: O(h1 + h2) where h1 is the height of the first tree and h2 is the height of the second tree

"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        
        if not p and not q:
            return True
        if (p and not q) or (not p and q):
            return False
        
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)