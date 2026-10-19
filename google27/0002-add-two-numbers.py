"""
Problem:
given two numbers represented each in their linked list in reverse order
E.g. 123 = 3 -> 2 -> 1
we want to add the two numbers together and represent it also as a linked list in reverse order

Notes:
- since the linked lists are in reverse order, we can just do elementary school addition
- so we'll have a carry to keep track of
- we go from 1s digit to 10s digit...
- there could be the case where one number is longer than the other so we need to have 2 more
  while loops to handle the rest (but only one will execute)
- and we can also have a carry left over so we also have to handle that
- use a dummy node to handle annoying edge case of linked list being empty

Time complexity: O(n) where n is the length of the longer linked list
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        
        dummy = ListNode()
        tail = dummy
        carry = 0
        cur1 = l1
        cur2 = l2

        while cur1 and cur2:

            val = carry + cur1.val + cur2.val
            tail.next = ListNode(val % 10)
            carry = val // 10

            tail = tail.next
            cur1 = cur1.next
            cur2 = cur2.next

        while cur1:

            val = carry + cur1.val
            tail.next = ListNode(val % 10)
            carry = val // 10

            tail = tail.next
            cur1 = cur1.next
        
        while cur2:
            val = carry + cur2.val
            tail.next = ListNode(val % 10)
            carry = val // 10

            tail = tail.next
            cur2 = cur2.next
        
        if carry == 1:
            tail.next = ListNode(1)
            
        return dummy.next