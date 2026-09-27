"""
Problem:
given a linked list, return true if there's a cycle and false otherwise

Notes:
- we can have a fast and slow pointer, if they ever equal each other, then we know there's a cycle
- the reason this is is because, notice that the slow pointer is moving by one, so therefore
  the distance between the slow pointer and fast pointer is increasing by one from this
  but also notice that the fast pointer is moving by two, so the distance between these two is
  decreasing by two
  therefore, we can conclude, that from every iteration, the distance between the slow and fast 
  pointer will decrease by one, and thus will eventually meet

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(1)
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head : ListNode) -> bool:
        

        slow = head
        fast = head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        
        return False