"""
Problem:
implement a stack but we also have getMin where we want to get the min val
in the stack

Notes:
- we can store tuples in the stack where the first part represents the val and the second
  part represents the min val so far 
- this will give us constant time for getMin

Time complexity:
- push: O(1)
- pop: O(1)
- top: O(1)
- getMin: O(1)

Auxiliary space:
- push: O(1)
- pop: O(1)
- top: O(1)
- getMin: O(1)
"""

class MinStack:

    def __init__(self):
        self.stck = [(float("inf"), float("inf"))]
        

    def push(self, value: int) -> None:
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