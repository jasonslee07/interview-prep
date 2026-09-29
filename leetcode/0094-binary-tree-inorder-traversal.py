"""
Problem:
given the root of a binary tree, return the inorder traversal


Notes:
- Inorder traversal means we first try to go as left as possible, and then we process the current node
and then we repeat this traversal on the right subtree
- for iterative solution, we use a stack as it represents the call stack of the recursive solution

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
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        if not root:
            return []

        return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)

class SolutionIterative:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        
        res = []
        cur = root
        stck = []

        while stck or cur:

            while cur:
                stck.append(cur)
                cur = cur.left
            
            cur = stck.pop()
            res.append(cur.val)
            cur = cur.right

        return res