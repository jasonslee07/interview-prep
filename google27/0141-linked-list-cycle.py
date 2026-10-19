"""
Problem:
given the head of a linked list, determine if there's a cycle

Notes:
- use fast and slow pointer, if they ever meet then there's a cycle
- the reason this is is because let's say the fast and slow pointer are in the cycle
    - the slow pointer moves up by 1 increasing the gap between the slow and fast pointer by one
    - the fast pointer moves up by 2 decreasing the gap between the slow and fast pointer by two
    - so that means for every iteration, the gap is shrinking by (2 - 1)
    - therefore, they are guaranteed to meet in a cycle

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
"""

import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False