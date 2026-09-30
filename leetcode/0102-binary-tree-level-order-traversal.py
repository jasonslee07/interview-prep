"""
Problem:
given the root of a binary tree, return its BFS (level order traversal)

Notes:
- use a queue
- get the size of the queue, which is how many elements are on that level

Time complexity: O(n) where n is the # of nodes
Auxiliary space: O(n) where n is the # of nodes
"""

import deque
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if not root:
            return []
            
        q = deque()
        q.append(root)
        res = []

        while q:
            
            size = len(q)
            level = []

            for _ in range(size):

                cur = q.popleft()
                level.append(cur.val)

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            
            res.append(level)

        return res