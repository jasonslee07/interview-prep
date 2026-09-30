"""
Problem:
Given a BINARY SEARCH TREE, find the lowest common ancestor of p and q

Notes:
- lets set the lower value of p and q to left and the higher value to right
- since this is a binary search tree, the lowest common ancestor must have a value that is 
  in between left and right
- if cur node is greater than right, then we have to search the left subtree
- if cur node is less than left, then we have to search the right subtree
- make sure to read the question carefully to realize that we're given a BINARY SEARCH TREE

Time complexity: O(h) where h is the height of the tree
Auxiliary space: O(1) 
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':


        cur = root
        left = min(p.val, q.val)
        right = max(p.val, q.val)
        
        while cur:

            # we found our target
            if left <= cur.val <= right:
                return cur
            
            # we need to search the left subtree
            if right < cur.val:
                cur = cur.left
            else:
                cur = cur.right
        
        return None