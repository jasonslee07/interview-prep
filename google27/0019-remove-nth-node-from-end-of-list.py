"""
Problem:
given the head of a linked list, remove the nth node from the end

Notes:
- we can have a fast pointer which goes out n times and then we move both the slow pointer
  and fast pointer by one until the fast.next is None
    - this will put the slow pointer at the spot before the nth node from the end
- use a dummy node to handle edge cases

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        
        dummy = ListNode()
        dummy.next = head

        fast = dummy
        slow = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next:
            fast = fast.next
            slow = slow.next
        
        slow.next = slow.next.next

        return dummy.next