"""
Problem:
- given a list of weights and number of days, return the min capacity such that 
  we can ship out all the packages within days
- e.g. Input: weights = [1,2,3,4,5,6,7,8,9,10], days = 5
Output: 15
Explanation: A ship capacity of 15 is the minimum to ship all the packages in 5 days like this:
1st day: 1, 2, 3, 4, 5
2nd day: 6, 7
3rd day: 8
4th day: 9
5th day: 10

Notes:
- this is very similar to koko eating bananas
- our lower bound for the binary search will be max(weights) since the capacity needs to hold at
  least the max weight
- our upper bound will be sum(weights) since anything more than that won't make a difference in res
- visualize capacity as an array and perform binary search on it
- for each proposed cap, we will calculate how many days it takes and see if it's less than our limit
- if it is, then we want to see if there's possibly a lower cap, otherwise we need a higher cap

Time complexity: O(nlgm) where n is the length of weights and m is the max(weights)
Auxiliary space: O(1)
"""

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        
        # notice that capacity must be >= max(weights)
        # this is very similar to the koko eating bananas
        # our range will be max(weights) ... sum(weights)

        l = 0
        r = 0
        for weight in weights:
            l = max(l, weight)
            r += weight
        
        res = 0

        while l <= r:

            cap = (l + r) // 2

            curDays = 0
            curWeight = 0

            for weight in weights:

                if curWeight + weight > cap:
                    curWeight = 0
                    curDays += 1
                curWeight += weight
            
            curDays += 1

            # we want to search a smaller capacity
            if curDays <= days:
                res = cap
                r = cap - 1
            else:
                l = cap + 1

        return res