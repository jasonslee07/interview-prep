"""
Problem:
determine the first missing positive number in nums
e.g.
Input: nums = [3,4,-1,1]
Output: 2
Explanation: 1 is in the array but 2 is missing.

Notes:
- notice how the result is guaranteed to be between [1...len(nums) + 1]
- this means that when we come across elements that are less than 1 or greater than len(nums) we can just
  ignore it (in the case the answer is len(nums) + 1, we'll return it at the end)
- so for each valid element, we treat that value as an index - 1 and we set nums[that index] to be negative
  to mark that value exists
- in the beginning, we need to set all elements <= 0 to be len(nums) + 1 (since this doesn't affect our answer)

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        
        for i in range(len(nums)):
            if nums[i] <= 0:
                nums[i] = len(nums) + 1
        
        for num in nums:
            pos = abs(num) - 1
            if pos < len(nums):
                nums[pos] = -abs(nums[pos])

        for i in range(len(nums)):

            if nums[i] > 0:
                return i + 1

        return len(nums) + 1