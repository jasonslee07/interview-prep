"""
Problem:
determine if the tree is height balanced

Notes:
- just compute the height but at each step, we will see if that subtree is height balanced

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
    def isBalanced(self, root: TreeNode | None) -> bool:
        
        balanced = True
        def height(cur: TreeNode):

            if not cur:
                return 0

            leftHeight = height(cur.left)
            rightHeight = height(cur.right)

            if abs(leftHeight - rightHeight) > 1:
                nonlocal balanced
                balanced = False

            return 1 + max(leftHeight, rightHeight)
        
        height(root)
        return balanced