"""
Problem:
Given an array of nums, return the first missing positive
E.g. nums = [1,2,0], res = 3
E.g. nums = [6,7,8], res = 1
E.g. nums = [1,-1,3], res = 2

Notes:
- one way to solve this is the sort the list, but this would be a nlgn solution
- another way to solve this is the convert the array to a hashset, and then we have constant
  lookup time to search from 1..len(arr) to find first missing positive, and this would be a linear
  solution but also linear extra space
- a linear solution and O(1) auxiliary space is to use the input array to flag which elements are present
  by marking them negative
- note that since we're finding the first missing positive, negative elements are useless, so we
  change them to 0s
- since it's guaranteed that our solution is within 1..(len(arr) + 1), we can skip elements
  that aren't in that bound
- if we have to mark a 0 as negative, we can set it to -(len(arr) + 1) since len(arr) + 1 isn't a meaningful value
- note that when we mark an element as negative, we don't just want to flip it's sign, we want to ensure it stays negative
  as there could be duplicates and it could have already been negative

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        n = len(nums)
        for i in range(n):

            if nums[i] < 0:
                nums[i] = 0
            
        for i in range(n):

            if nums[i] != 0 and abs(nums[i]) <= n:

                index = abs(nums[i]) - 1
                if nums[index] == 0:
                    nums[index] = -(n + 1)
                else:
                    nums[index] = -abs(nums[index])

        for i in range(n):

            if nums[i] >= 0:
                return i + 1

        return n + 1