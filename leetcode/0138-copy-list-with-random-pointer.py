"""
Problem:
given a singly linked list where each node also has a pointer pointing to a random node
in the linked list, create a deep copy of this linked list

Notes:
- we should create a hashmap where we map the original node to the corresponding new node
- this will allow us to have constant lookup time for connecting both next and random
- note that to handle the edge case of next or random pointing to none, we should have a key value
  in our hashmap of None -> None

Time complexity: O(n) where n is the # of nodes
Auxiliary space: O(n) where n is the # of nodes
"""

# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Node) -> Node:

        cur = head
        m = {None: None}

        while cur:

            m[cur] = Node(cur.val)
            cur = cur.next
        
        cur = head

        while cur:
            m[cur].next = m[cur.next]
            m[cur].random = m[cur.random]
            cur = cur.next
        
        return m[head]