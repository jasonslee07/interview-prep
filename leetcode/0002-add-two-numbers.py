"""
Problem:
given two linked lists that represent numbers in reverse, add them and return the resulting
linked list in reverse
E.g.Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.

Notes:
- one way to do this is to convert both of the linked lists to integers, then add it,
  and then turn that integer into a linked list
- the second way to do this is to create the new linked list as you go through l1 and l2
  so you would be doing carrys and all that

Time complexity: O(n + m) where n and m are lengths of both linked lists respectively
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        

        multiplier = 1
        cur = l1
        num1 = 0

        while cur:
            num1 += cur.val * multiplier
            multiplier *= 10
            cur = cur.next
        
        multiplier = 1
        cur = l2
        num2 = 0

        while cur:
            num2 += cur.val * multiplier
            multiplier *= 10
            cur = cur.next
        
        res = num1 + num2

        if res == 0:
            return ListNode(0)

        dummy = ListNode()
        cur = dummy
        while res > 0:
            cur.next = ListNode(res % 10)
            res //= 10
            cur = cur.next
        
        return dummy.next



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution2:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        

        cur1 = l1
        cur2 = l2
        carry = 0
        dummy = ListNode()
        resCur = dummy

        while cur1 and cur2:
            
            resCur.next = ListNode((cur1.val + cur2.val + carry) % 10)
            carry = (cur1.val + cur2.val + carry) // 10
            cur1 = cur1.next
            cur2 = cur2.next
            resCur = resCur.next
        
        while cur1:
            resCur.next = ListNode((cur1.val + carry) % 10)
            carry = (cur1.val + carry) // 10
            cur1 = cur1.next
            resCur = resCur.next

        while cur2:
            resCur.next = ListNode((cur2.val + carry) % 10)
            carry = (cur2.val + carry) // 10
            cur2 = cur2.next
            resCur = resCur.next

        if carry == 1:
            resCur.next = ListNode(1)
            
        return dummy.next