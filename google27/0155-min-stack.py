"""
Problem:
implement all normal ops of stack
but also implement getMin() which gets the min element in the stack in O(1) time

Notes:
- the stack can store tuples where its (value, min value seen so far)
- remember to handle edge case of pushing and the stack is empty

Time complexity: O(1) for all ops
Auxiliary space: O(1) for all ops
"""

class MinStack:

    def __init__(self):
        self.stck = []

    def push(self, value: int) -> None:
        prev = value if not self.stck else self.stck[-1][1]
        self.stck.append((value, min(value, prev)))

    def pop(self) -> None:
        self.stck.pop()
        

    def top(self) -> int:
        return self.stck[-1][0]
        

    def getMin(self) -> int:
        return self.stck[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()