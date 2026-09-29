"""
Problem:
given the root of two binary trees, determine if the second tree is a subtree of the first tree

Notes:
- create a sameTree helper that determines if two trees are the same
- for every node in our main subtree, we will call the sameTree with that node and the subRoot

Time complexity: O(n * m) where n is the # of nodes of root and m is the # of nodes of subRoot
Auxiliary space: O(n + m) where n is the # of nodes of root and m is the # of nodes of subRoot
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        

        def sameTree(p, q):

            if not p and not q:
                return True
            if (not p and q) or (p and not q):
                return False
            if p.val != q.val:
                return False

            return sameTree(p.left, q.left) and sameTree(p.right, q.right)
        
        same = False
        def dfs(cur, subroot):

            if not cur:
                return
            
            nonlocal same
            same = same or sameTree(cur, subroot)

            dfs(cur.left, subroot)
            dfs(cur.right, subroot)

        dfs(root, subRoot)
        return same