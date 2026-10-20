"""
Problem:
return the level order traversal of binary tree

Notes:
- bfs
- handle edge case if tree is empty

Time complexity: O(n) where n is the size of the tree
Auxiliary space: O(n) where n is the size of the tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        
        if not root:
            return []

        res = []
        q = deque()
        q.append(root)

        while q:
            
            level = []

            for i in range(len(q)):

                cur = q.popleft()
                level.append(cur.val)

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            
            res.append(level)

        return res