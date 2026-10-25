"""
Problem:
given a rotated sorted array which may have duplicates, determine if the target exists
e.g. Input: nums = [2,5,6,0,0,1,2], target = 0
Output: true

Notes:
- this is just the same as the original rotated sorted array problem except
  with one small difference
- on the original problem, we could identify whether we were in the left portion or right portion
- however, since there's duplicates, there may be a case when nums[mid] == nums[r] in which case
  we don't know if we're in the left or right portion, so we just decrement r and try again

Time complexity:
- Worst case: O(n) where n is the size of nums
- Best case: O(lgn) where n is the size of nums

Auxiliary space: O(1)
"""

class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        
        l = 0
        r = len(nums) - 1

        while l <= r:

            mid = (l + r) // 2

            if nums[mid] == target:
                return True

            
            if nums[mid] == nums[r]:
                r -= 1
            # mid is in the left portion
            elif nums[mid] > nums[r]:
                
                # we want to search left
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1

            # mid is in the right portion
            else:

                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return False