"""
Problem:
given a list of nums, return all unique triplets that sum up to 0
E.g. Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]

Notes:
- first sort the array
- then we will have there pointers
- the i pointer will just go through the array normally
- and then the j and k pointer will be like a subproblem of twosum
- the subproblem is that we're trying to find j and k where nums[j] + nums[k] == nums[i]
- since we can't have duplicate triplets, when we inc j, we keep doing it until we reach a new num
- same for i

Time complexity: O(n^2) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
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

                    while j < k and nums[j] == nums[j + 1]:
                        j += 1
                    
                    j += 1
            
            while i < len(nums) - 2 and nums[i] == nums[i + 1]:
                i += 1
            i += 1

        return res