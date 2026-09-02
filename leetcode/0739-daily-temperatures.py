"""
Problem:
given a list of temperatures, where the index represents the day
return a list that represents how many days until a greater temperature occurs
E.g. Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]

Notes:
- use a stack that stores the INDEXES
- go through each temperature and then continuously pop from that stack while the temperature the
  peeked index corresponds to is lower than the current temperature
- the diff in indexes is the days to wait
- can also instead add a pair of temperature, index to the stack to make it slightly more intuitive

Time complexity: O(n) where n is the length of temperatures
Auxiliary space: O(n) where n is the length of temperatures
"""


from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        

        stack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):

            while stack and temperatures[stack[-1]] < temperatures[i]:

                index = stack.pop()
                res[index] = i - index
            
            stack.append(i)
            
    
        return res