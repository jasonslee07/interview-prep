"""
Problem:
given an unsorted list of nums, determine the length of the longest consecutive sequence
E.g. Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.

Notes:
- convert the list to a hashset
- we know we're at the start of a sequence if n - 1 doesn't exist in the hashset
- so if we have start of sequence, we keep incrementing n until we can't anymore

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        s = set(nums)  
        res = 0

        for num in s:

            # start of sequence
            if num - 1 not in s:
                
                count = 1
                n = num + 1

                while n in s:
                    n += 1
                    count += 1

                res = max(res, count)

        return res