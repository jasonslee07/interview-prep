"""
Problem:
Find the slowest eating speed (k bananas per hour) needed to 
finish all piles of bananas within h hours.
Can only eat from one pile per hour. If a pile has fewer than k bananas, 
it still takes the full hour to finish it.

Notes:
- visualize k as an array from 1 to max(piles)
    - reason why its max(piles) is because if we have anything greater than max(piles) it doesnt change anything
- we can perform bianry search on that "k array", where each search, we calculate the number
  of hours it takes to eat all those bananas
- if # hours is too small, we should see if there's a smaller k
- if # hours too big, it's invalid so we need to have bigger k

Time complexity: O(nlgm) where n is the size of piles and m is the max in piles
Auxiliary space: O(1)
"""

import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:


        l = 1
        r = 1

        for pile in piles:
            r = max(pile, r)

        while l <= r:

            k = (l + r) // 2

            curHours = 0
            for pile in piles:
                curHours += math.ceil(pile / k)
            
            if curHours <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        
        return res