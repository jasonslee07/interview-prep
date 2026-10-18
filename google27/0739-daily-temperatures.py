"""
Problem:
given an array of temperatures return an array where each element represents
the # of days until a warmer temperature is reached
E.g. Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]

Notes:
- use a stack
- the stack will be monotonically non-increasing
- at each temperature, keep popping from stack while top is less than 
- store the indices in the stack, not the value

Time complexity: O(n) where n is the size of temperatures
Auxiliary space: O(n) where n is the size of temperatures
"""

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        stck = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):

            while stck and temperatures[stck[-1]] < temperatures[i]:
                index = stck.pop()
                res[index] = i - index

            stck.append(i)

        return res