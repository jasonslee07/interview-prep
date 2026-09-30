"""
Problem:
given a BST, return the kth smallest element

Notes:
- notice that in a BST, if we perform an in order traversal, we will get all the elements
  in sorted order
- so what we can do is perform inorder traversal, and also keep a counter that increments every iteration
- when that counter is equal to k, then we are on the kth smallest element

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
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        
        res = 0
        count = 0
        def dfs(cur: TreeNode):
            
            if not cur:
                return
            
            dfs(cur.left)
            
            nonlocal res
            nonlocal count
            count += 1
            if count == k:
                res = cur.val

            dfs(cur.right)

        dfs(root)
        return res