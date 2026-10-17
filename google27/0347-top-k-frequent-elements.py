"""
Problem:
given a list of nums, return the top k most freq elements
E.g. Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

Notes:
- use a hashmap to count the freq of each element
- then we can have an array where the index will represent the freq and in each position
  will be an array of the elements that have that freq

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
        for i in range(len(freq) - 1, -1, -1):

            res += freq[i]
            k -= len(freq[i])

            if k == 0:
                return res