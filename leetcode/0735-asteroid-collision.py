"""
Problem:
given a list of asteroids that are represented as numbers, return the final state of the asteroids
positive indicates that asteroid is moving to the left and negative moving to the right
an asteroid that is moving to the left can collide with an asteroid moving to the right
the larger number asteroid will win, meaning that it will still be there, while the smaller number one will be gone
All asteroids move at the same speed

Notes:
- use a stack to keep track of current state of asteroids
- positive asteroids, add to stack
- negative asteroids, then keep popping from stack until its either empty or its also negative or
  that positive one is bigger

Time complexity: O(n) where n is the length of asteroids
Auxiliary space: O(1) where n is the length of asteroids
"""

from typing import List

class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stck = []

        for asteroid in asteroids:

            if asteroid > 0:
                stck.append(asteroid)
            else:
          
                while stck and stck[-1] > 0 and stck[-1] < abs(asteroid):
                    stck.pop()
                
                if not stck or stck[-1] < 0:
                    stck.append(asteroid)
                elif stck[-1] == abs(asteroid):
                    stck.pop()
        
        return stck