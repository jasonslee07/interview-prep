"""
Problem:
given a BST, delete the node with key

Notes:
- since this is a BST, we cna search for the key in O(h) time
- if the key is larger than the current val, then we search right
  if the key is less than the current val, then we search left
- when we're doign the searching, we can do that recursively
- once we found the node, there are 4 cases
    1. no children so just return None
    2. only left child exist so return left child
    3. only right child exist so return right child
    4. both children exist so replace the key with the inorder successor
- note that for case 4, we also have to recursively delete that inorder successor

Time complexity: O(h) where h is the height of the tree
Auxiliary space: O(h) where h is the height of the tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        
        if not root:
            return None

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:

            if not root.left and not root.right:
                return None
            if not root.left and root.right:
                return root.right
            if root.left and not root.right:
                return root.left

            # both children exist
            cur = root.right

            while cur.left:
                cur = cur.left
            
            root.val = cur.val
            root.right = self.deleteNode(root.right, cur.val)

        return root
            