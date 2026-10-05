"""
Problem:
you are given a list of stones where stones[i] is the weight of the ith stone
we will smash together the two heaviest stones, let's call x and y
- if those two heaviest stones have the same weight, then both of them are gone
- if x < y then y's weight turns into y-x
we repeat this process until either no stones or 1 stone exists
return the weight of that one stone, or if zero stones exist then 0

Notes:
- we can store the stones in a max heap
- in python to do this, convert all vals in stones to negative and then add it to our "min heap"
- we repeadetly pop from the heap until we either have no stones or one stone left
- if x < y then we add x-y (since it's supposed to be -(y-x)) to the heap

Time complexity: O(nlgn)
Auxiliary space: O(1)
"""

import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        

        for i in range(len(stones)):
            stones[i] = -stones[i]
        
        heapq.heapify(stones)

        while len(stones) > 1:

            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)

            if x < y:
                heapq.heappush(stones, x-y)
        
        if len(stones) == 1:
            return -stones[0]
        return 0