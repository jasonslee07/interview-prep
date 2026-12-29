"""
Problem:
implement a stack but popping from the stack will pop and return the most frequent element in the stack
notice that the pop op doesn't pop the entirety of the most frequent element, just an instance of it
if there is a tie for the most freq element, then the tie breaker is whichever one was most recent (i.e. the normal behavior of a stack)

e.g.
push 5
push 7
push 5
push 7
push 4
push 5
[5,7,5,7,4,5]
pop -> 5
[5,7,5,7,4]
pop -> 7
[5,7,5,4]


notes:
- we first have a freq map to map each elemnt to its count
- we then also have a mapping where the key is the frequency and the val is a list of all elements that have that freq
- when pushing, we simply increase the count for that element, and then we add that element to its
  corresponding group
- when popping, we want to pop from the group that has the highest key (the highest freq) but we don't have this info
  so we should also have another variable that keeps track of the maxFreq
- when we pop, we just update all three pieces of info
- note that if the current group becomes empty after a pop, we don't need to scan the entire freq map to find the highest
  freq. it is guaranteed that the next highest freq is just maxFreq - 1

Time complexity:
- push: O(1)
- pop: O(1)

Auxiliary space:
- push: O(1)
- pop: O(1)
"""

import defaultdict
class FreqStack:

    def __init__(self):
        self.freq = {}
        self.groups = defaultdict(list)
        self.maxFreq = 0

    def push(self, val: int) -> None:
        self.freq[val] = self.freq.get(val, 0) + 1
        self.groups[self.freq[val]].append(val)
        self.maxFreq = max(self.maxFreq, self.freq[val])

    def pop(self) -> int:
        
        res = self.groups[self.maxFreq].pop()
        self.freq[res] -= 1

        if not self.groups[self.maxFreq]:            
            self.maxFreq -= 1

        return res 

        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()