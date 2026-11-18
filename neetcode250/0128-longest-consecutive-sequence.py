"""
Problem:
determine the length of the longest consecutive sequence in nums
nums may have duplicates
e.g. Input: nums = [100,4,200,1,3,2]
Output: 4

Notes:
- we first add all of nums to a hashset
- notice that we know we're at the start of a new sequence if there isn't a prev val
- so for every start of a sequence, we just keep incrementing until we can't anymore
- since nums may have duplicates, we want to loop through the hashset, NOT nums

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        s = set(nums)
        res = 0

        for num in s:

            # start of new sequence
            if num - 1 not in s:

                cur = num + 1

                while cur in s:
                    cur += 1
                
                res = max(res, cur - num)
        
        return res