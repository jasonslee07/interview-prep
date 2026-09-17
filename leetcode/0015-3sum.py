"""
Problem:
given list of nums, return all triplets that add up to 0
All triplets must be unique

Notes:
- if we first sort the array, we can then have one pointer loop through the array, acting
as one of the values in the triplet, and then we perform the subproblem of two sum on the rest
of the array
- Note that since all triplets must be unique, when incrementing i pointer, we should keep
incrementing until we get a DIFFERENT value
- same for either k or j
- note that auxiliary space is linear because of the sort

Time complexity: O(n^2) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort()
        res = []
        i = 0

        while i < len(nums) - 2:

            j = i + 1
            k = len(nums) - 1

            while j < k:
                
                s = nums[i] + nums[j] + nums[k]
                if s < 0:
                    j += 1
                elif s > 0:
                    k -= 1
                else:
                    res.append([nums[i], nums[j], nums[k]])

                    j += 1

                    while j < k and nums[k] == nums[k - 1]:
                        k -= 1
                    k -= 1
            
            while i < len(nums) - 2 and nums[i + 1] == nums[i]:
                i += 1
            
            i += 1

        return res