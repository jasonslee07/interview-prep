"""
Problem:
given the head of a linked list, reverse it

Notes:
- we have two pointers, a prev (which initially set to None) and cur
- for each iteration, we just set cur.next = prev and then we move everything up by one
- we need a tmp var to keep the cur.next before manipulating the pointers

Time complexity: O(n) where n is the length of the linked list
Auxiliary space; O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        
        prev = None
        cur = head

        while cur:

            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        return prev