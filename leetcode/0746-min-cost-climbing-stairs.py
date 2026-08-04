"""
Problem:
Cost represents an array where each element is the cost of that stair
We can either climb 1 or 2 steps and we can start at index 0 or 1, and the end can be last element
or second to last element
Return the min cost

Notes:
- use array DP to keep track of the current cost so far
- can also do this reverse where we start from end, and each element will represent the cost
  to reach the end
- can also either do this in-place, or even only have an array of size 2 and will then have O(1) space
- remember that the end can either be the last element or second to last element

Time complexity: O(n) where n is the length of cost
Auxiliary space: O(n) where n is the length of cost
"""

import List

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        res = [0] * len(cost)

        res[0] = cost[0]
        res[1] = cost[1]

        for i in range(2, len(res)):
            res[i] = min(res[i - 1], res[i - 2]) + cost[i]
        
        return min(res[-1], res[-2])