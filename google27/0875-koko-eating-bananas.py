"""
Problem:
we have piles of bananas and we need to finish eating all those bananas within h hours
determine the min eating speed to finish all bananas within h hours
notice that if our eating speed is for example 3, and we have a pile of 7 bananas, it will take 3 hours to finish

Notes:
- we can visualize binary search on the range 1..max(piles)
- notice that having an eating speed of > max(piles) is the same is max(piles)
- for each proposed k, we will get the # of hours needed to finish all bananas
- after the while loop, l is the smallest integer greater than what we want
  and r is the largest integer smaller than what we want
- we want l

Time complexity: O(nlgm) where n is the size of piles and m is max(piles)
Auxiliary space: O(1)
"""

import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        l = 1
        r = max(piles)

        while l <= r:

            k = (l + r) // 2
            hours = 0

            for pile in piles:
                hours += math.ceil(pile / k)
            
            if hours <= h:
                r = k - 1
            else:
                l = k + 1
        
        return l