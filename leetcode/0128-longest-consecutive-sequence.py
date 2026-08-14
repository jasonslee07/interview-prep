"""
Problem:
Given array of nums (unsorted), determine the longest consecutive sequence
E.g. nums = [100,4,200,1,3,2], res = 4 since the longest sequence is 1,2,3,4

Notes:
- the start of a sequence is when the number before the start doesn't exist
- we use a hashset for constant look up time
- the inner while loop will run at most n times, so this is a n + n time complexity, not n^2

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0

        s = set(nums)
        longest = 1

        for num in s:

            # start of new sequence
            if num - 1 not in s:

                consecutive = 1
                nextNum = num + 1
                
                while nextNum in s:
                    nextNum += 1
                    consecutive += 1
                
                longest = max(longest, consecutive)
        
        return longest