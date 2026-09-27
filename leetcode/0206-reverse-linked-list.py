"""
Problem:
given a linked list, reverse it and return the new head

Notes:
- we basically have three pointers, the prev, the cur, and next
- we first point prev to None since it makes sense that the first node will now point to None
- and then we keep going while cur, and at each step we need to store the next, so we don't lose it
- and we need to change all the pointers
- and then at the end, notice that cur will be None, so we return prev

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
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

            n = cur.next
            cur.next = prev
            prev = cur
            cur = n
        
        return prev