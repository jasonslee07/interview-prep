"""
Problem:
given a list of nums and an integer k, rotate nums to the right by k (it loops back around)
e.g. Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]

Notes:
- notice that if we reverse the array, and then reverse the first k elements, and then reverse
the rest of the array, we end up with the result
- mod k in the beginning since k can be greater than len(nums)

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        if k == 0:
            return

        k = k % len(nums)

        # reverse the array
        i = 0
        j = len(nums) - 1

        while i < j:

            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp

            i += 1
            j -= 1
        
        i = 0
        j = k - 1
 
        while i < j:

            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp

            i += 1
            j -= 1

        i = k
        j = len(nums) - 1

        while i < j:

            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp

            i += 1
            j -= 1