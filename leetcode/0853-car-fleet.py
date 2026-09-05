"""
Problem:
we have a position array and speed array representing the position and speed of cars, 
where the i-th car of the position array corresponds to the i-th car of the speed array
When one car catches up to another car, they become a car fleet and then travel together at the same
speed of the slower car. all the cars of a car fleet have the same positions when travelling
Determine how many car fleets there are at the position: target

Notes:
- we want to calculate the time it takes for each car to reach the target
- we now have the time, and we know that a faster time means that car will catch up to a slower
  time car, but this is only true if the slower car is in front of the faster car
- therefore, we have to sort the position array
- we then use a stack to store the time of the car fleets
- while the top of the stack (the car fleet time) is less than or equal to the current car,
  that means the car fleet will catch up to that car and that car will then become part of 
  the car fleet

Time complexity: O(nlgn) where n is the number of cars
Auxiliary space: O(n) where n is the number of cars
"""

import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        res = [(0, 0, 0)] * len(position)

        for i in range(len(position)):
            res[i] = (position[i], speed[i], (target - position[i]) / speed[i])
            
        res.sort()

        stck = [res[0][2]]

        for i in range(1, len(res)):

            while stck and stck[-1] <= res[i][2]:
                stck.pop()
            
            stck.append(res[i][2])
        
        return len(stck)