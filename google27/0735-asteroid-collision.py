"""
Problem:
given a list of asteroids where each element represents an asteroid weight
the asteroid positions are the indexes
Negative weight asteroids move left while positive weight asteroids move right
If two asteroids collide, the larger one will destroy the smaller one
If they are the same weight, then both get destroyed
Return the final state of the asteroids
E.g. Input: asteroids = [5,10,-5]
Output: [5,10]

Notes:
- we can use a stack
- when we come across a negative weight asteroids we will continually pop from stack while
  the top is smaller weight and stack not empty and top is not negative weight
- we then need to check if the top of stack is same weight as asteroid, if it is then 
  we pop and don't add that negative weight
- if the stack is empty or top is negative, then we add that negative asteroid

Time complexity: O(n) where n is the size of asteroids
Auxiliary space: O(n) where n is the size of asteroids
"""

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        
        stck = []

        for asteroid in asteroids:

            if asteroid < 0:

                while stck and stck[-1] > 0 and stck[-1] < abs(asteroid):
                    stck.pop()
                
                if not stck or stck[-1] < 0:
                    stck.append(asteroid)
                elif stck[-1] == abs(asteroid):
                    stck.pop()
            else:
                stck.append(asteroid)
        
        return stck