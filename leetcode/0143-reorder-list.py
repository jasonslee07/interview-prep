"""
Problem:
- given a linkedlist, reorder it so that we alternate between the beginning and end elements (converge to middle)
E.g. Input: head = [1,2,3,4]
Output: [1,4,2,3]

can visualize it as two pointers, one at beginning and one at end, and then we converge to middle


Notes:
- notice that the reordering is just the first half of the linkedlist merged with the 
  reversed second half of the linked list
- so there's 3 parts to this
    1. find the mid point, this can be done using fast and slow pointer
    2. reverse the second part of linked list
    3. merge the two parts
- be careful, at the end we check .next in the while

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
        
        # first find the middle
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        

        # reverse that second portion
        
        prev = None
        cur = slow

        while cur:

            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        # merge the two portions

        print("test")
        cur1 = head
        cur2 = prev

        while cur1.next and cur2.next:
            
            nxt1 = cur1.next
            cur1.next = cur2

            nxt2 = cur2.next
            cur2.next = nxt1

            cur1 = nxt1
            cur2 = nxt2