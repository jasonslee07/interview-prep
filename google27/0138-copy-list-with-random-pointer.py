"""
Problem:
given a linked list where each node also has a pointer pointing to a random node, make 
a deep copy of the linked list

Notes:
- make a hashmap mapping all the old nodes to the new nodes
- then we can easily build the new linked list since all the new nodes are now initialized

Time complexity: O(n) where n is the length of the linked list
Auxiliary space: O(n) where n is the length of the linked list
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

import Optional
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        dummy = Node(0)
        tail = dummy
        cur = head
        m = {None: None}

        while cur:
            tail.next = Node(cur.val)
            tail = tail.next
            m[cur] = tail
            cur = cur.next  
        
        cur1 = head
        cur2 = dummy.next

        while cur1:
            cur2.random = m[cur1.random]
            cur1 = cur1.next
            cur2 = cur2.next

        return dummy.next