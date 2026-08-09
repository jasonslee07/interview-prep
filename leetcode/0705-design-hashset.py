"""
Problem:
design a hashset

Notes:
- since there will be at most 10^4 calls, we use the hash function key % 10**4
- using a linkedlist here to handle collisions is called chaining

Time complexity:
- init: O(B) where B is the bucket count
- add: O(1) for average
- remove O(1) for average
- contains O(1) for average

Auxiliary space:
- O(n + B) where n is the number of distinct keys and B is the bucket count
"""

class ListNode:
    def __init__(self, val : int):
        self.val = val
        self.next = None

class MyHashSet:

    def __init__(self):
        self.arr = [None] * (10**4)

    def add(self, key: int) -> None:

        if not self.arr[key % (10**4)]:
            self.arr[key % (10**4)] = ListNode(key)
        else:

            cur = self.arr[key % (10**4)]

            while cur.next:

                if cur.val == key:
                    return
                
                cur = cur.next
            
            if cur.val == key:
                return 

            cur.next = ListNode(key)
        
    def remove(self, key: int) -> None:

        cur = self.arr[key % (10**4)]

        if not cur:
            return

        if cur.val == key:
            self.arr[key % (10**4)] = cur.next
            return
        while cur.next:

            if cur.next.val == key:
                cur.next = cur.next.next
                return

            cur = cur.next

    def contains(self, key: int) -> bool:
        
        cur = self.arr[key % (10**4)]

        while cur:

            if cur.val == key:
                return True

            cur = cur.next

        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)