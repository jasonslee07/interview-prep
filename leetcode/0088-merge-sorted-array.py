"""
Problem:
given a list of nums1 and nums2, you want to merge them in sorted order
nums1 will have n 0s at the end where n is the number of elements in nums2
E.g.
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]

Notes:
- it would be easiest to go backwards, so we start filling in from the end of nums1
- note that at the end, there may be some elements left over in nums2 so we need to fill the rest
  if there are any
- also note that if there are elements left over in nums1 (the case where we fill in all of nums2)
  we don't need a while to fill in as it will just already be in nums1 sorted
"""

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        k = len(nums1) - 1
        i = m - 1
        j = n - 1

        while i >= 0 and j >= 0:

            if nums1[i] >= nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            
            k -= 1
        
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1