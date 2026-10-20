"""
Problem:
implement a LRU
we can store key value pairs in our cache
when we do any sort of op on a pair (get, put update), that pair gets pushed to the most recently used
when we put and the size of our cache is greater than the capacity, we delete the least recently
used cache

Notes:
- we can use a doubly linked list where the start will represent the LRU and the end will represent
  the most recently used
- we want a hashmap that maps keys -> node so that we can have constant
  lookup time and so we can also delete the node and move the node around in the linked list in
  constant time
- when we perform some op on a node, we should delete it and add it to the end

Time complexity: O(1) for each op
Auxiliary space: O(1) for each op
"""

class ListNode:

    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.size = 0
        self.start = ListNode()
        self.end = ListNode()
        
        self.start.next = self.end
        self.end.prev = self.start

        self.m = {}

    def get(self, key: int) -> int:

        if key in self.m:

            cur = self.m[key]

            cur.prev.next = cur.next
            cur.next.prev = cur.prev

            cur.next = self.end
            self.end.prev.next = cur

            cur.prev = self.end.prev
            self.end.prev = cur

            return cur.val
        
        return -1

    def put(self, key: int, value: int) -> None:
        
        if key in self.m:
            cur = self.m[key]
            cur.val = value
            cur.prev.next = cur.next
            cur.next.prev = cur.prev

            cur.next = self.end
            self.end.prev.next = cur

            cur.prev = self.end.prev
            self.end.prev = cur

            return
        
        # add key to rear

        self.end.prev.next = ListNode(key, value, self.end, self.end.prev)
        self.end.prev = self.end.prev.next

        self.m[key] = self.end.prev
        self.size += 1

        if self.size > self.cap:
            del self.m[self.start.next.key]

            self.start.next = self.start.next.next
            self.start.next.prev = self.start
            self.size -= 1
        


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)