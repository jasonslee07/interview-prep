"""
Problem:
return the top k most frequent elements in nums

Notes:
- we can use an idea similar to bucket sort
- we will have an array of size n + 1, and the index represents the frequency and the
  elements are lists of elements in nums with that frequency
- note that our freq array will never be more than n + 1 size

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        m = {}

        for num in nums:
            m[num] = m.get(num, 0) + 1
        
        freq = [[] for _ in range(len(nums) + 1)]

        for key in m:
            freq[m[key]].append(key)
        
        res = []

        i = len(freq) - 1

        while k > 0:
            
            for val in freq[i]:
                res.append(val)
                k -= 1
            
            i -= 1

        return res