"""
Problem:
Implement a LRU (least recently used) cache class
So we want to be able to put key value pairs, and then retrieve those values given a key
Whenever we retrieve a key or update a key, its now considered the "most recently used"
We also have a capacity
If we ever go over the capacity, then we will remove the least recently used keys

Notes:
- we can use a doubly linked list to handle this, where the start of the list
  will be the LRU cache. So when adding key value pairs, we will be adding to the end
  of the linked list
- for constant lookup time of key value pairs, we will also have a hashmap, where the key
  will be the key but the value will a pointer to the node that will have a (key,value) pair
    - the reason we do this is because there may be cases where we need to delete from somewhere
      in the middle of the LL, so this would allow constant deletion rather than us having
      to do a linear search through the LL

Time complexity: O(1) for each operation
Auxilairy space: O(1) for each operation
"""

class ListNode:


    def __init__(self):
        self.key = 0
        self.val = 0
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.length = 0
        self.map = {}
        self.start = ListNode()
        self.end = ListNode()

        self.start.next = self.end
        self.end.prev = self.start

    def get(self, key: int) -> int:

        if key not in self.map:
            return -1

        # remove from LL
        cur = self.map[key]

        cur.prev.next = cur.next
        cur.next.prev = cur.prev

        # add to end

        self.end.prev.next = cur
        cur.next = self.end
        cur.prev = self.end.prev
        self.end.prev = cur

        return self.map[key].val
        
        

    def put(self, key: int, value: int) -> None:

        if key in self.map:
            self.map[key].val = value

            # remove
            cur = self.map[key]
            cur.prev.next = cur.next
            cur.next.prev = cur.prev
        else:
            self.map[key] = ListNode()
            self.length += 1

        # now add this at the end
        tmp = self.end.prev

        self.end.prev = self.map[key]
        self.end.prev.key = key
        self.end.prev.val = value

        self.end.prev.prev = tmp
        tmp.next = self.end.prev

        self.end.prev.next = self.end

        # remove node from beginning
        if self.length > self.capacity:

            self.map.pop(self.start.next.key)
            self.start.next.next.prev = self.start
            self.start.next = self.start.next.next
            self.length -= 1
        

    
# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)