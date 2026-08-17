"""
Problem:
implement push, pop, top, and empty functions of a stack using queues

Note:
- it is not possible to have both push() and pop() constant time using queues
- can either have push() be O(1) and pop() be O(n) or have push() be O(n) and pop() be O(1)
- this solution is the former
- if user will be pushing more, then do the former. if user will be popping and peeking more, then do the later

Time complexity:
- push: O(1)
- pop: O(n)
- top: O(n)
- empty: O(1)

Auxiliary space: O(n)
"""

from collections import deque

class MyStack:

    def __init__(self):
        self.queue = deque()
        

    def push(self, x: int) -> None:
        self.queue.append(x)

    def pop(self) -> int:
        
        for i in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
        
        return self.queue.popleft()

    def top(self) -> int:
        for i in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
        
        res = self.queue.popleft()
        self.queue.append(res)
        return res

    def empty(self) -> bool:

        return len(self.queue) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()