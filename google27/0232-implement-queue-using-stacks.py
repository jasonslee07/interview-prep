"""
Problem:
implement the ops of a queue using only stack ops

Notes:
- pushing is the same
- when we pop we need to get to the bottom of the stack so we'll use another stack
  to store all elements except the last one
- notice that we don't actually have to add all the elements back from our temp stack to the 
  original stack
- if we ever want to pop again, we then have constant time access

Time complexity:
- push: O(1)
- pop: O(1) amortized
- peek: O(1) amortized
- empty: O(1)
"""

class MyQueue:

    def __init__(self):
        self.stck1 = []
        self.stck2 = []

    def push(self, x: int) -> None:
        self.stck1.append(x)

    def pop(self) -> int:
        
        if self.stck2:
            return self.stck2.pop()

        for _ in range(len(self.stck1) - 1):
            self.stck2.append(self.stck1.pop())
        
        return self.stck1.pop()
        

    def peek(self) -> int:

        if self.stck2:
            return self.stck2[-1]
        
        for _ in range(len(self.stck1) - 1):
            self.stck2.append(self.stck1.pop())

        toRet = self.stck1.pop()
        self.stck2.append(toRet)
        return toRet
        

    def empty(self) -> bool:

        return len(self.stck1) == 0 and len(self.stck2) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()