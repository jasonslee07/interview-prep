"""
Problem:
implement all the ops of a queue only using stack ops

Notes:
- pushing is just appending to the stack
- when we pop, notice how we need another stack to push all the elements into (now the elements are in reverse)
  and then we can get the top of the temp stack, and after we're done, we need to move all elements back
  to the original stack
    - however, we don't actually need to move the elements back to the original stack
    - we can keep popping from that second stack
    - when we push, we push to the original stack

Time complexity:
- push: O(1)
- pop: O(1) amortized
- peek: O(1) amortized
- empty: O(1)

Auxiliary space:
- push: O(1)
- pop: O(1)
- peek: O(1)
- empty: O(1)
"""

class MyQueue:

    def __init__(self):
        self.stck = []
        self.stck2 = []
    
    def push(self, x: int) -> None:
        self.stck.append(x)

    def pop(self) -> int:
        if not self.stck2:
            for _ in range(len(self.stck)):
                self.stck2.append(self.stck.pop())
        return self.stck2.pop()

    def peek(self) -> int:
        if not self.stck2:
            for _ in range(len(self.stck)):
                self.stck2.append(self.stck.pop())
        return self.stck2[-1]

    def empty(self) -> bool:
        return len(self.stck) == 0 and len(self.stck2) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()