"""
Problem:
given two sorted linked lists, merge them together so that the final output is a sorted linked list

Notes:
- don't think of doing this "in place". Instead think of it as "creating a new list" (but we're not actually)
- We can create a dummy node, and then we can just traverse simply through both lists and whichever
  value is smaller we will add on to the dummy node
- so its kinda like we're creating a new linked list but also not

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

        while list1 and list2:

            if list2.val <= list1.val:
                cur.next = list2
                list2 = list2.next
            else:
                cur.next = list1
                list1 = list1.next

            cur = cur.next
        
        if list1:
            cur.next = list1
        if list2:
            cur.next = list2
            
        return dummy.next