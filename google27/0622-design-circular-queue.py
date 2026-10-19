"""
Problem:
implement a circular queue

Notes:
- since we want fast access to both the front and rear of queue, a doubly linked list
  is a good data structure to represent this
- use dummy nodes for the head and tail
- when we enqueue, we add it to the end of the linked list, so the tail
- when we dequeue, we delete it at the front of the linked list, so the head

Time complexity: O(1) for each op
Auxiliary space: O(1) for each op
"""

class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.cap = k
        self.size = 0
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def enQueue(self, value: int) -> bool:

        if self.isFull():
            return False

        self.tail.prev.next = ListNode(value)
        self.tail.prev.next.next = self.tail
        self.tail.prev.next.prev = self.tail.prev
        self.tail.prev = self.tail.prev.next

        self.size += 1
        return True
        

    def deQueue(self) -> bool:

        if self.isEmpty():
            return False

        self.head.next = self.head.next.next
        self.head.next.prev = self.head

        self.size -= 1
        return True

        

    def Front(self) -> int:

        if self.isEmpty():
            return -1
        
        return self.head.next.val
        
    def Rear(self) -> int:

        if self.isEmpty():
            return -1

        return self.tail.prev.val
        

    def isEmpty(self) -> bool:

        return self.size == 0
        

    def isFull(self) -> bool:

        return self.size == self.cap
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()