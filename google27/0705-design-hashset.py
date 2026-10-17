"""
Problem:
design a hashset
there will be no more than 10^4 operations

Notes:
- we will initialize an array of size 10^4 since that's the # of ops performed
- to handle collisions, we'll use chaining
- use dummy nodes to simplify edge cases of adding/removing in the linked list
- since linked list is an object, we have to use for _ in range to initialize the array

Time complexity: O(1) amortized cost for all ops
Auxiliary space: O(1) for all ops
"""

class ListNode:

    def __init__(self, val):
        self.val = val
        self.next = None
class MyHashSet:

    def __init__(self):
        self.set = [ListNode(0) for _ in range(10**4)] 

    def add(self, key: int) -> None:
        cur = self.set[key % (10**4)]

        while cur.next:

            if cur.next.val == key:
                return
            cur = cur.next

        cur.next = ListNode(key)

    def remove(self, key: int) -> None:

        cur = self.set[key % (10**4)]

        while cur.next:
            
            if cur.next.val == key:
                cur.next = cur.next.next
                return
            cur = cur.next
        

    def contains(self, key: int) -> bool:

        cur = self.set[key % (10**4)].next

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