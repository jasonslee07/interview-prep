"""
Problem:
return the right side view of the tree
so if a person was standing to the right and looking at the tree, what would they see

Notes:
- it be intuitive to think it's just all the nodes in the very right subtree, but this is not always true
- we should use BFS
    - at each level of BFS, notice that the last node in the queue is what we want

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
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        if not root:
            return []

        q = deque()
        q.append(root)
        res = []

        while q:
            
            res.append(q[-1].val)
            size = len(q)

            for _ in range(size):
                
                cur = q.popleft()

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
    
        return res