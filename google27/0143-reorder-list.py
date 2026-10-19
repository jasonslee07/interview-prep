"""
Problem:
we want to reorder the list so that its like first node points to last node which points
to second node which points to second to last node ...

Notes:
- first find the mid point of linked list
- then reverse the second portion
- then merge the two portions together

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        

        # find the midway point

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
    
        # reverse second portion of linked list
        cur = slow
        prev = None

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp


        # merge the two portions together

        cur1 = head
        cur2 = prev

        while cur1.next and cur2.next:
            tmp1 = cur1.next
            tmp2 = cur2.next

            cur1.next = cur2
            cur2.next = tmp1

            cur1 = tmp1
            cur2 = tmp2
        
        return head


