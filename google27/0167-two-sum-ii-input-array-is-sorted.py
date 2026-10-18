"""
Problem:
given a sorted list of numbers, return the indices (1-indexed) of two numbers
that add up to target

Notes:
- since the array is sorted, we can have two pointers, one at beginning and one at end
- we calcualte the sum of those two pointers and if it's greater than target then we need
  to decrease our sum so we need to decrease the right pointer
- vice versa for if less than target

Time complexity: O(n) where n is the size of numbers
Auxiliary space: O(1)
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        

        i = 0
        j = len(numbers) - 1

        while i < j:

            if numbers[i] + numbers[j] > target:
                j -= 1
            elif numbers[i] + numbers[j] < target:
                i += 1
            else:
                return [i + 1, j + 1]