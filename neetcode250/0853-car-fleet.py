"""
Problem:
we are given a list of cars where each car pos is represented in position
and the speed is represented in speed
We want to determine the number of car fleets that will arrive at target
a car fleet is when a faster car catches up to a slower car, and they then go at the speed
of the slower car

Notes:
- we should first sort the cars by its position, but to make sure we don't lose track of its 
  correspondence with the speed, we will create a new array of tuple (pos, speed)
- we then traverse through that cars array, and for each car, we calculate the time it takes
  to reach the target
- if the top of our stack (an earlier car) as time that is less than our current time, that means
  the car fleet associated with the top of stack will catch up with our current car and will then
  become a single car fleet
- so we repeadetly pop from stack while previous car fleets catch up to current car

Time complexity: O(nlgn) where n is the # of cars
Auxiliary space: O(n) where n is the # of cars
"""

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:

        cars = []
        for i in range(len(position)):
            cars.append((position[i], speed[i]))
        
        cars.sort()
        stck = []

        for i in range(len(cars)):
            time = (target - cars[i][0]) / cars[i][1]

            while stck and stck[-1] <= time:
                stck.pop()
            
            stck.append(time)
        
        return len(stck)