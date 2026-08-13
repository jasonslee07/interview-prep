"""
Problem: 
- Given array of nums, return the top k most frequent elements in a list
- The order of what we return doesn't matter
- it is guaranteed that the solution is unique (e.g. we can't have arr=[1,2,3], k=2)
- it is guaranteed that k is valid 

Notes:
- have a hashmap to count the occurences of each number
- Then have an array where the index represents the frequency
- Since multiple numbers can have the same frequency, our array needs to have arrays
- When initializing this, do arr=[[] for _ in range(len(nums))], NOT arr=[[]] * len(nums)
  as this will cause only shallow copies

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        m = {}

        for num in nums:
            m[num] = m.get(num, 0) + 1

        arr = [[] for _ in range(len(nums))]

        for key in m:
            arr[m[key] - 1].append(key)
        
        i = len(arr) - 1
        res = []

        while k > 0:

            if arr[i]:
                res += arr[i]
                k -= len(arr[i])
            
            i -= 1

        return res