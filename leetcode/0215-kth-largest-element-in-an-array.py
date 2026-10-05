"""
Problem:
given a list of nums, return the kth largest

Notes:
- one way we could do this is just sort it but this would be nlgn
- if we instead convert to min heap, this would now be n + (n - k)lgn

Time complexity: O(n + (n-k)lgn)
Auxiliary space: O(1)
"""

import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        
        heapq.heapify(nums)

        size = len(nums)
        for _ in range(size - k):
            heapq.heappop(nums)
        
        return heapq.heappop(nums)