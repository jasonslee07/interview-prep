"""
Problem:
we want to implement a class that can support a stream of nums and at any given point we can
retrieve the kth largest val in nums. we will only add to this dataset, not remove

Notes:
- we can have a min heap (min value is stored at the root)
- we will only keep k elements in the heap
    - this will result in the heap only having the k largest elements (since we are popping from
      the root, so if we have more than k elements, we will pop from the root, eliminating all the
      smaller values)

Time complexity: O(mlgk) where m is # of calls made to add()
Auxiliary space: O(k)
"""

import heapq
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.minHeap = nums
        heapq.heapify(self.minHeap)
        self.k = k

        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:

        heapq.heappush(self.minHeap, val)

        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        
        return self.minHeap[0]

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)