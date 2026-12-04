"""
Problem:
given a list of temperatures, we want to return an array answer where
answer[i] represents the number of days after the ith day
until a warmer temperature is reached

Notes:
- we use a stack that is monotonically non-increasing
- we store the indices in the stack, not the val
    - this is because we want access to both the indice and val

Time complexity: O(n) where n is the size of temperatures
Auxiliary space: O(n) where n is the size of temperatures
"""

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        answer = [0] * len(temperatures)

        stck = []

        for i in range(len(temperatures)):
  
            while stck and temperatures[stck[-1]] < temperatures[i]:
                j = stck.pop()
                answer[j] = i - j
            
            stck.append(i)

        return answer