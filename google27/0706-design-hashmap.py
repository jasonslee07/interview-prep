"""
Problem:
implement the three basic ops of a hashmap
there will be at most 10^4 ops performed

Notes:
- since there is at most 10^4 ops performed, we initialize an array of size 10^4
- we will use chaining to handle collisions
- use dummy nodes to simplify edge cases of adding/removing to the linked list
- each node of the linked list will have a key and val
- remember that if the key already exists when we are put() then just change the val

Time complexity: O(1) average cost for each op
Auxiliary space: O(1) for each op
"""

class ListNode:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:

    def __init__(self):
        self.map = [ListNode(0,0) for _ in range(10**4)]

    def put(self, key: int, value: int) -> None:

        cur = self.map[key % (10**4)]

        while cur.next:

            if cur.next.key == key:
                cur.next.val = value
                return

            cur = cur.next

        cur.next = ListNode(key, value)
        

    def get(self, key: int) -> int:

        cur = self.map[key % (10**4)].next

        while cur:

            if cur.key == key:
                return cur.val
            cur = cur.next
        
        return -1
        

    def remove(self, key: int) -> None:

        cur = self.map[key % (10**4)]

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