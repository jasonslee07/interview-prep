"""
Problem:
given a list of nums, return all unique quadruplets that sum up to target

Notes:
- same as 3Sum but an extra loop

Time complexity: O(n^3) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        
        res = []

        nums.sort()
        i = 0
        while i < len(nums) - 3:

            j = i + 1

            while j < len(nums) - 2:

                l = j + 1
                r = len(nums) - 1

                while l < r:

                    s = nums[i] + nums[j] + nums[l] + nums[r]

                    if s < target:
                        l += 1
                    elif s > target:
                        r -= 1
                    else:
                        res.append([nums[i], nums[j], nums[l], nums[r]])

                        while l < len(nums) - 1 and nums[l] == nums[l + 1]:
                            l += 1
                        l += 1
                
                while j < len(nums) - 1 and nums[j] == nums[j + 1]:
                    j += 1
                j += 1

            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            i += 1
                
        return res