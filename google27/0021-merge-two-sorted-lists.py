"""
Problem:
given two sorted linked lists, merge them so that the result is in sorted order

Notes:
- don't think of this as merging them "in-place"
- we can kinda think about it as making a new linked list (but we're not actually)
- so we'll create a dummy node and then add to it whatever node is smaller in the cur1 and cur2

Time complexity: O(n + m) where n is the length of list1 and m is the length of list2
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """


        dummy = ListNode()
        cur = dummy

        cur1 = list1
        cur2 = list2

        while cur1 and cur2:

            if cur1.val < cur2.val:
                cur.next = cur1
                cur1 = cur1.next
            else:
                cur.next = cur2
                cur2 = cur2.next
            cur = cur.next
        
        if cur1:
            cur.next = cur1
        if cur2:
            cur.next = cur2
        return dummy.next