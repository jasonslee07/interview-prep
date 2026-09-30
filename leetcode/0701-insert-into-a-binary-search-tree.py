"""
Problem:
given a BST, insert a val into it

Notes:
- if the val is less than cur, then we explore left subtree
- if the val is greater than cur, then we explore right subtree
- remember to check for base case if tree is initially empty
- at the end of the loop, cur will be at the spot we want to put the val, but we really
  need the previous (parent) spot so that we can set the pointers
    - so we will keep a prev pointer

Time complexity: O(h) where h is the height
Auxiliary space: O(1)
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        
        if not root:
            root = TreeNode()
            root.val = val
            return root

        prev = None
        cur = root

        while cur:
            
            prev = cur
            # search left subtree
            if val < cur.val:
                cur = cur.left
            # search right subtree
            else:
                cur = cur.right
        
        if val > prev.val:
            prev.right = TreeNode()
            prev.right.val = val
        else:
            prev.left = TreeNode()
            prev.left.val = val
        
        return root