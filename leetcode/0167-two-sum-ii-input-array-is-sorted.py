"""
Problem:
- given a list of numbers that is sorted, and a target, return the indices
  of two numbers that add up to target
- a solution is guaranteed
- when returning indices, return it as 1-indexed (who tf made this problem)

Notes:
- since the array is sorted, we can use two pointers
- if the sum is larger than target, then we know to decrease the right pointer
- vice versa for left pointer
- kinda reminds me of binary search

Time complexity: O(n) where n is the length of numbers
Auxiliary space: O(1)
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        

        i = 0
        j = len(numbers) - 1

        while i < j:

            if numbers[i] + numbers[j] < target:
                i += 1
            elif numbers[i] + numbers[j] > target:
                j -= 1
            else:
                return [i + 1,j + 1]

        return None