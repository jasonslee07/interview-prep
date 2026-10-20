"""
Problem:
given a BST, insert val into it

Notes:
- just iteratively go down the BST until we hit None
- if target is greater than current val, then we want to explore right portion
- if target is less than current val, then we want to explore left portion
- keep a prev pointer so that we can actually connect the new node

Time complexity: O(h) where h is the height of the tree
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
            return TreeNode(val)
            
        cur = root
        prev = None

        while cur:
            
            prev = cur
            if val > cur.val:
                cur = cur.right
            else:
                cur = cur.left
        
        if val > prev.val:
            prev.right = TreeNode(val)
        else:
            prev.left = TreeNode(val)
        
        return root