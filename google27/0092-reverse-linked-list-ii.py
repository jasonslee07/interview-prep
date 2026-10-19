"""
Problem:
given a linked list we want to reverse the portion of the linked list
between index left and right (if the linked list had 1-indexes)

Notes:
- we get a l pointer to position before left and r pointer to position after right
- we then reverse the linked list and then we do some pointer manipulation

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        
        dummy = ListNode()
        dummy.next = head

        l = dummy

        for _ in range(left - 1):
            l = l.next
        
        r = dummy
        for _ in range(right + 1):
            r = r.next
        
        
        prev = None
        cur = l.next

        while cur != r:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        l.next.next = r
        l.next = prev

        return dummy.next