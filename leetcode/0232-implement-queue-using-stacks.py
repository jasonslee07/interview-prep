"""
Problem:
Using only stacks, implement the operations of a Queue in amortized O(1)

Notes:
- when popping, you can use another stack to move all the elements from the current stack to that one
  this way you will get the reverse order and the correct popped element
- but notice that we don't actually have to add this reverse order back to the original stack
- we can just keep it as is for future pops
- so when the second stack is empty, then we move all the elements from original stack to that one
- if it's not empty, then we simply pop from the second stack

Time complexity: amortized O(1) for all operations
Auxiliary space: O(n) for total structure
"""

class MyQueue:

    def __init__(self):
        self.stck = []
        self.temp = []

    def push(self, x: int) -> None:
        self.stck.append(x)

    def pop(self) -> int:
        
        if not self.temp:
            for _ in range(len(self.stck)):
                self.temp.append(self.stck.pop())
        
        return self.temp.pop()
            
    def peek(self) -> int:

        if not self.temp:
            for _ in range(len(self.stck)):
                self.temp.append(self.stck.pop())
        
        return self.temp[-1]


    def empty(self) -> bool:
        return len(self.stck) == 0 and len(self.temp) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()