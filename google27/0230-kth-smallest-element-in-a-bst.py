"""
Problem:
return the kth smallest element in the bst

Notes:
- just do inorder traversal over the bst
- inorder traversal will give us the elements in sorted order
- so then it's trivial from there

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
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        
        res = []
        def inorder(cur):

            if not cur:
                return
            
            inorder(cur.left)
            res.append(cur.val)
            inorder(cur.right)
        
        inorder(root)
        return res[k - 1]