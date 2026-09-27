"""
Problem:
given a linked list, and integer left and right
we want to reverse the portion of the linkedlist between left and right
E.g. Input: head = [1,2,3,4,5], left = 2, right = 4
Output: [1,4,3,2,5]

Notes:
- create a dummy node so we dont have to handle edge cases
- move the left pointer to one before the left spot
- move the right pointer to the right spot
- pointer manipulate the node before and after our "reversed" section
- reverse the section
- remember that we return dummy.next, NOT head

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
        r = dummy
        for _ in range(left - 1):
            l = l.next
        for _ in range(right):
            r = r.next

        
        tmp = l.next
        l.next = r
        l = tmp
        
        r = r.next
        prev = r

        while l != r:
            
            tmp = l.next
            l.next = prev
            prev = l
            l = tmp

        return dummy.next