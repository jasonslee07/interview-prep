"""
Problem:
given a binary tree, return the right side view

Notes:
- you can't just go to the left subtree everytime
- we can do BFS and at each level the rightside view is the rear of the queue

Time complexity: O(n) where n is the size of the tree
Auxiliary space: O(n) where n is the size of the tree
"""

import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        
        if not root:
            return []
        q = deque()
        q.append(root)
        res = []

        while q:

            size = len(q)

            for _ in range(size - 1):

                cur = q.popleft()

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            
            cur = q.popleft()
            res.append(cur.val)

            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)
        
        return res