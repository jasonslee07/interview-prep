"""
Problem:
we are given a list of points in the form [x,y] and we want to return the k closest
points to the origin (0,0)

Notes:
- one easy way would just be to sort the distances of all the points, and this would be nlgn
- but if we use a min heap we can get it to n + klgn

Time complexity: O(n + klgn) where n is the size of points
Auxiliary space: O(n) where n is the size of points
"""

import math
import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        
        distances = []

        for point in points:
            d = math.sqrt(point[0]**2 + point[1]**2)
            distances.append((d,point))

        heapq.heapify(distances)
        res = []
        while k > 0:
            res.append(heapq.heappop(distances)[1])
            k -= 1
   
        return res