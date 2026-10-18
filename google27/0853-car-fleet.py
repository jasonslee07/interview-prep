"""
Problem:
you're given a list of position and speed where each represents the position
and speed of the ith car respectively
If a car catches up to another car, they become a car fleet and move at the same speed
and move together in the same position at any point
Return how many car fleets there are at distance target

Notes:
- we should sort the position array
- but since we don't want to lose the correspondence with the speed array,
  we will make a new array that has (position, speed) and then sort that
- we will go through the cars array in reverse and for each car, we calculate the time
  it will take to reach target
- if the time is faster than the time on the stack, then we know it will catch up and become a car fleet
  before reaching target, so we don't add it to the stack
- there's probably also a way to do this with just a couple vars instead of stack but whatever

Time complexity: O(nlgn) where n is the # of cars
Auxiliary space: O(nlgn) where n is the # of cars
"""

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = []

        for i in range(len(position)):
            cars.append((position[i], speed[i]))
        
        cars.sort()

        #stack will store the time
        stck = [(target - cars[-1][0]) / cars[-1][1]]
        for i in range(len(cars) - 2, -1, -1):

            #calculate time 
            time = (target - cars[i][0]) / cars[i][1]

            if time > stck[-1]:
                stck.append(time)
        
        return len(stck)