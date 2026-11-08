"""
Problem:
implement a hashmap and the 3 basic ops of it
there will be at most 10^4 ops performed

Notes:
- use chaining
- we will have an array of size 10^4, each intialized with a dummy node
- each linked list node should have a key and val
- when doing put, we go to the node before the end, and then add on to it
    - but if we come across the key, then we just update its corresponding val
- get is trivial
- remove is the same thing as put but just removing instead
- hash function is key % 10^4

Time complexity:
- put: O(1) average
- get: O(1) average
- remove: O(1) average

Auxiliary space:
- put: O(1)
- get: O(1)
- remove: O(1)
"""

class ListNode:

    def __init__(self, key=0, val=0, next=None):
        self.key = key
        self.val = val
        self.next = next

class MyHashMap:

    def __init__(self):
        self.hashmap = [ListNode() for _ in range(10**4)]

    def put(self, key: int, value: int) -> None:
        index = key % (len(self.hashmap))

        cur = self.hashmap[index]

        while cur.next:

            if cur.next.key == key:
                cur.next.val = value
                return
            
            cur = cur.next

        cur.next = ListNode(key, value)

    def get(self, key: int) -> int:

        index = key % (len(self.hashmap))
        cur = self.hashmap[index].next

        while cur:

            if cur.key == key:
                return cur.val
            
            cur = cur.next
        
        return -1

    def remove(self, key: int) -> None:

        index = key % (len(self.hashmap))
        cur = self.hashmap[index]

        while cur.next:

            if cur.next.key == key:
                cur.next = cur.next.next
                return
            
            cur = cur.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)