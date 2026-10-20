"""
Problem:
determine if the tree of subRoot is a subtree in the tree "root"

Notes:
- just perform dfs over every node in the main tree and for each node we check
  isSameTree

Time complexity: O(n*m) where n is the size of the "root" tree and m is the size of the "subRoot" tree
Auxiliary space: O(h) where h is the height of the "root" tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        

        def isSameTree(p, q):

            if not p and not q:
                return True
            if (not p and q) or (p and not q):
                return False
            
            return p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        

        def dfs(cur):

            if not cur:
                return False
            
            return isSameTree(cur, subRoot) or dfs(cur.left) or dfs(cur.right)
        
        return dfs(root)