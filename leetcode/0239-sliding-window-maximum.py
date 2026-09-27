"""
Problem:
given a list of nums and window size k, return a res that contains the max from each window
E.g. Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation: 
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7

Notes:
- we can use a monotonically decreasing deque so that way the max element is always on the left
- when we're adding to the deque, we want to keep popping until the top (right) is larger than cur element
- make sure to popleft from deque if its no longer in our window
- notice that at each iteration we can just add the left element in our deque to res
  since our deque is decreasing

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        
        q = deque()
        res = []
        i = 0
        for j in range(len(nums)):

            
            while q and q[-1] < nums[j]:
                q.pop()
            
            q.append(nums[j])
            
            if j - i + 1 == k:
                res.append(q[0])
                
                if q[0] == nums[i]:
                    q.popleft()
                i += 1
        
        return res