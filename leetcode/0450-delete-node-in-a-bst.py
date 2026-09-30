"""
Problem:
given a bst and key, delete that key from the bst

Notes:
- use recursion
- when we find the key there are 4 cases
    1. cur has no children, in which case we just delete
    2. cur has only a left child, in which case we just repoint to left
    3. cur has only a right child, in which case we just repoint to right
    4. cur has both children
        - can either do inorder predecessor or inorder successor, i did IOS
        - once we replace the cur val with the IOS, don't forget that we need to recursively
          call the deleteNode on the right subtree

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

        cur = root

        # search the left subtree
        if key < cur.val:
            cur.left = self.deleteNode(cur.left, key)
        # search the right subtree
        elif key > cur.val:
            cur.right = self.deleteNode(cur.right, key)
        # we found the node to delete
        else:

            # 4 cases
            
            # no children
            if not cur.left and not cur.right:
                return None
            elif not cur.left and cur.right:
                return cur.right
            elif not cur.right and cur.left:
                return cur.left
            
            cur = cur.right

            while cur.left:
                cur = cur.left
            
            root.val = cur.val
            root.right = self.deleteNode(root.right, cur.val)
        
        return root