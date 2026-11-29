"""
Problem:
implement the operations of a stack using only queues

Notes:
- pushing is just pushing to the queue
- when popping, notice how the element we want is on the right of the queue but we can only pop from the left
    - so we pop from the queue, and add that to the end (the right side) - we do this size - 1 times
    - then at the end, the element we want is on the left so we pop and return that
- top is the same just add the res back to the queue

Time complexity:
- push: O(1)
- pop: O(n) where n is the size of q
- top: O(n) where n is the size of q
- empty: O(1)

Auxiliary space:
- push: O(1)
- pop: O(1)
- top: O(1)
- empty: O(1)
"""

import deque
class MyStack:

    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)

    def pop(self) -> int:
        size = len(self.q)
        for _ in range(size - 1):
            self.q.append(self.q.popleft())
        
        return self.q.popleft()

    def top(self) -> int:
        size = len(self.q)
        for _ in range(size - 1):
            self.q.append(self.q.popleft())
        
        res = self.q.popleft()
        self.q.append(res)
        return res

    def empty(self) -> bool:
        return len(self.q) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()