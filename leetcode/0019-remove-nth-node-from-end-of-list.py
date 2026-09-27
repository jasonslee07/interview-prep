"""
Problem:
given a linked list, remove the nth node from the end
E.g. Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

Notes:
- we can have two pointers, and we move the second pointer n times, and then we move both
  pointers until the right one reaches the end. once this happens our left pointer will be where
  the deletion happens
- to deal with annoying edge cases, we should have a dummy node that points to the head
  we will start our left pointer from the dummy node
- remember to return dummy.next, not head, as the head could have been removed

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

        fast = head

        for _ in range(n):
            fast = fast.next
        
        slow = dummy

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next