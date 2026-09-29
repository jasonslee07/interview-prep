"""
Problem:
Implement a circular queue which is just a queue that connects back to itself at the end

Notes:
- we can use a doubly linked list to represent this
- use dummy nodes, start and end to avoid annoying edge cases

Time complexity: O(1) for all operations
Auxiliary space: O(1) for all operations
"""

class ListNode:

    def __init(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.start = ListNode()
        self.end = ListNode()
        self.start.next = self.end
        self.end.prev = self.start

        self.k = k
        self.length = 0

    def enQueue(self, value: int) -> bool:
        
        if self.isFull():
            return False
        # remove from beginning of LL

        tmp = self.start.next
        self.start.next = ListNode()
        self.start.next.val = value
        self.start.next.prev = self.start
        self.start.next.next = tmp
        tmp.prev = self.start.next

        self.length += 1

        return True

    def deQueue(self) -> bool:

        if self.isEmpty():
            return False

        # remove from end of LL
        self.end.prev.prev.next = self.end
        self.end.prev = self.end.prev.prev

        self.length -= 1

        return True

    def Front(self) -> int:

        if self.isEmpty():
            return -1

        return self.end.prev.val


    def Rear(self) -> int:

        if self.isEmpty():
            return -1
            
        return self.start.next.val
        

    def isEmpty(self) -> bool:
        return self.length == 0

    def isFull(self) -> bool:
        return self.length == self.k


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()