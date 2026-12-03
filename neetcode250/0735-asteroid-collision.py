"""
Problem:
we are given a list of asteroids where asteroids[i] is the weight of the ith asteroid
all asteroids move at the same speed
negative asteroids are moving to the left and positive asteroids move to the right
when two asteroids collide, the bigger one wins (meaning that the smaller one explodes)
if colliding asteroids are the same size, then they both explodes
determine the final state of the asteroids

Notes:
- we can use a stack
- if an asteroid is positive, then we just add it to our stack
- otherwise if it's negative, we repeadtly pop from our stack while its bigger than the
  asteroid on top of stack and while the top of stack is a pos asteroid and stack is nonempty
- we also need to check if the top of stack is same size as current asteroid, in that case
  we pop from stack and we don't append anything

Time complexity: O(n) where n is the size of asteroids
Auxilairy space: O(1)
"""

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        
        stck = []

        for asteroid in asteroids:

            if asteroid > 0:
                stck.append(asteroid)
            else:
                while stck and 0 < stck[-1] < abs(asteroid):
                    stck.pop()
                
                if not stck or stck[-1] < 0:
                    stck.append(asteroid)
                elif stck[-1] == abs(asteroid):
                    stck.pop()
        return stck