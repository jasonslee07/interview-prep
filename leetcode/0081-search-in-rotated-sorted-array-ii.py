"""
Problem:
given a rotated sorted array where there may be duplicates, return true if target is found

Notes:
- this problem makes no sense
- if the element at left equals the element at middle, then we have to increment left
- split into 4 cases
    1. we are in left portion: nums[l] < nums[m]
        1a. target is between left and middle so search left
        1b. target is between middle and right so search right
    2. we are in right portion
        2a. target is between middle and right so search right
        2b. target is between left and middle so search left

Time complexity: O(n) worst case but O(lgn) best case
Auxiliary space: O(1)
"""

class Solution:

    def search(self, nums: list[int], target: int) -> bool:
        


        l = 0
        r = len(nums) - 1


        while l <= r:

            m = (l + r) // 2

            if nums[m] == target:
                return True
            if nums[l] == nums[m]:
                l += 1
            # we are in the left portion
            elif nums[l] < nums[m]:

                # search the left
                if nums[l] <= target < nums[m]:
                    r = m - 1
                # otherwise, search the right
                else:
                    l = m + 1
            # we are in the right portion
            else:

                # search the right
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
            
        return False