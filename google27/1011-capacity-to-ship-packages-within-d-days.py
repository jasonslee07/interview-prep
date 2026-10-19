"""
Problem:
we are given a list of package weights, and certain # of days we need to ship all these
packages by
determine the min capacity the ship needs to ship all these packages within the # of days

Notes:
- this is like koko eating bananas
- we perform binary search on the range max(weights)...sum(weights)
- the reason why the lower bound is max(weights) is because if it was any lower
  then it would be impossible to ship everything
- after the while loop, l represents the smallest integer larger than our target
  and r represents the largest integer smaller than our target
- we want l because we want the smallest capacity that's still valid

Time complexity: O(nlgm) where n is the size of weights and m is sum(weights)
Auxiliary space: O(1)
"""

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        
        l = max(weights)
        r = sum(weights)

        while l <= r:

            capacity = (l + r) // 2
            count = 0
            d = 1

            for weight in weights:
                count += weight
                if count > capacity:
                    count = weight
                    d += 1
            
            if d > days:
                l = capacity + 1
            else:
                r = capacity - 1
        
        return l