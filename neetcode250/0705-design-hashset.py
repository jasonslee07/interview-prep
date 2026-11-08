"""
Problem:
design a hashset, including the 3 basic ops
There will be at most 10^4 ops made

Notes:
- we can use chaining to do this
- we initially set our array to 10^4 since that's at most how many calls to be made
- we set each of those to a dummy node to handle edge cases easily
- add is just adding to the end of the Linked List but we stop if we come across key
- remove is the same but removing
- contains is trivial
- our hash function is the key % (len of hashset which is 10^4)

Time complexity:
- add: O(1) average
- remove: O(1) average
- contains: O(1) average

Auxiliary space:
- add: O(1)
- remove: O(1)
- contains: O(1)
"""

class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyHashSet:

    def __init__(self):
        self.hashset = [ListNode() for _ in range(10**4)]

    def add(self, key: int) -> None:
        index = key % (10**4)
        cur = self.hashset[index]

        while cur.next:

            if cur.next.val == key:
                return
            cur = cur.next
        
        cur.next = ListNode(key)
        

    def remove(self, key: int) -> None:
        index = key % (10**4)
        cur = self.hashset[index]

        while cur.next:

            if cur.next.val == key:
                cur.next = cur.next.next
                return
            
            cur = cur.next
        

    def contains(self, key: int) -> bool:
        
        index = key % (10**4)
        cur = self.hashset[index].next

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