"""
Problem:
given list of nums, return all UNIQUE groups of 4 numbers that add up to target

Notes:
- a good future practice would be to code up the solution for kthSum which requires recursion
- same as three sum but with just an extra loop and variable
- note that extra space is linear because of the sort

Time complexity: O(n^3) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums

"""

class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        
        nums.sort()
        res = []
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

                        while l < r and nums[r - 1] == nums[r]:
                            r -= 1

                        r -= 1
                        l += 1
                    
                while j < len(nums) - 2 and nums[j] == nums[j + 1]:
                    j += 1
                j += 1

            while i < len(nums) - 3 and nums[i] == nums[i + 1]:
                i += 1
            i += 1
        
        return res
