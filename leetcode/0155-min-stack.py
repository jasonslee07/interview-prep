"""
Problem:
Design a stack that supports all the normal stack operations but can also return the min
element in the stack. All functions should be constant time

Notes:
- at each node of the stack, also keep track of the min element at that moment
- use tuples to store the val and the min element of the stack at that point when that val was added

Time complexity: O(1) for all functions
Auxiliary space: O(n)
"""

class MinStack:

    def __init__(self):
        self.stck = []

    def push(self, value: int) -> None:

        if not self.stck:
            self.stck.append((value, value))
        else:
            self.stck.append((value, min(value, self.stck[-1][1])))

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