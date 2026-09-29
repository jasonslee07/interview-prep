"""
Problem:
given the root of a binary tree, return the longest path from one node to another

Notes:
- it might be intuitive to think the longest path will always pass through the root but this
  is now always the case
- we will calculate the height like normal, but at each step, we will calculate the height of
  left and height of right and see if that is a new longest path

Time complexity: O(n) where n is the # of nodes in the tree
Auxiliary space: O(n) where n is the # of nodes in the tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode) -> int:
        
        longest = 0
        def longestPath(cur: TreeNode):
            nonlocal longest

            if not cur:
                return 0

            leftHeight = longestPath(cur.left)
            rightHeight = longestPath(cur.right)

            longest = max(longest, leftHeight + rightHeight)

            return 1 + max(leftHeight, rightHeight)

        longestPath(root)
        return longest