"""
Problem:
design a hashmap

Notes:
- since there will be at most 10^4 calls, we use the hash function key % 10**4
- using a linkedlist here to handle collisions is called chaining

Time complexity:
- init: O(B) where B is the bucket count
- put: O(1) for average
- remove O(1) for average
- get O(1) for average

Auxiliary space:
- O(n + B) where n is the number of distinct keys and B is the bucket count
"""

class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:

    def __init__(self):
        self.hashmap = [None] * (10**4)

    def put(self, key: int, value: int) -> None:
        
        if not self.hashmap[key % len(self.hashmap)]:
            self.hashmap[key % len(self.hashmap)] = ListNode(key, value)
            return
        
        cur = self.hashmap[key % len(self.hashmap)]

        while cur.next:

            if cur.key == key:
                cur.val = value
                return
            cur = cur.next
        
        if cur.key == key:
            cur.val = value
        else:
            cur.next = ListNode(key, value)

    def get(self, key: int) -> int:
        
        cur = self.hashmap[key % len(self.hashmap)]

        while cur:

            if cur.key == key:
                return cur.val

            cur = cur.next

        return -1

    def remove(self, key: int) -> None:

        cur = self.hashmap[key % len(self.hashmap)]

        if not cur:
            return
        if cur.key == key:
            self.hashmap[key % len(self.hashmap)] = cur.next
            return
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