"""
Problem:
Given a binary tree, count the number of good nodes in the tree
A node is good if there are no nodes above it with a greater value

Notes:
- use dfs to traverse tree and keep track of the latest good value
- if current node is equal or greater than the latest good value, we are
    guaranteed that it is also equal or greater than all nodes above that

Time complexity: O(n) where n is the number of nodes
Auxiliary space: O(h) where h is the height of the tree, since we are using recursion
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        res = 0

        def dfs(cur: TreeNode, lastGood: int) -> None:
            nonlocal res
            if cur.val >= lastGood:
                lastGood = cur.val
                res += 1
            if cur.left:
                dfs(cur.left, lastGood)
            if cur.right:
                dfs(cur.right, lastGood)

        dfs(root, root.val)
        return res
