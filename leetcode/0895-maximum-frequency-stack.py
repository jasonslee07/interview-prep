"""
Problem:
implement a class that's a stack, but popping will return and pop the most frequent element 
(note that it's not ALL of the most frequent element, just one instance of it)
If there is a tie for most frequent, then it will pop and return the most recently added element

Notes:
- we can use a hashmap to store the counts of each element
- we can then have another hashmap that maps the count to groupings of elements

E.g. if I added 5,4,5,3,4,2,5
then my groupings would be
1 -> [5,4,3,2]
2 -> [5,4]
3 -> [5]

This will allow me to pop in constant time
We will keep a maxCount and when we pop, we can easily lookup this grouping and then pop
from the stack in that grouping
Notice that popping will also give us the most recently added if there's a tie
When a grouping is empty, we know that maxCount can be decremented

Time complexity:
- push: O(1)
- pop: O(1)

Auxiliary space: O(n)
"""

class FreqStack:

    def __init__(self):
        
        self.m = {}
        self.groups = {}
        self.maxCount = 0

    def push(self, val: int) -> None:
        
        self.m[val] = self.m.get(val, 0) + 1

        if not self.groups.get(self.m[val]):
            self.groups[self.m[val]] = [val]
        else:
            self.groups[self.m[val]].append(val)
        
        self.maxCount = max(self.maxCount, self.m[val])

    def pop(self) -> int:
        

        res = self.groups[self.maxCount].pop()
        self.m[res] -= 1
        if not self.groups[self.maxCount]:
            self.maxCount -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()