"""
Problem:
implement all the ops of a stack using only queue ops

Notes:
- append is normal
- when we pop we have to get the end of the queue so we have to pop all but one element
- we will add those elements back to end of the queue so we don't lose it
- top is same

Time complexity:
- push: O(1)
- pop: O(n) where n is the # of elements in the queue
- top: O(n) where n is the # of elements in the queue
- empty: O(1)

Auxiliary space: O(1) for all ops
"""

import deque
class MyStack:

    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)

    def pop(self) -> int:
        
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())
        
        return self.q.popleft()

    def top(self) -> int:

        for _ in range(len(self.q) - 1):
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