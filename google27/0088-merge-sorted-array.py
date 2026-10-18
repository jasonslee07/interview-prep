"""
Problem:
given two lists nums1 and nums2 both in non-decreasing order
we want to merge these two together so the result is in non-decreasing order
nums1 has dummy elements at the end so we have space to merge everything together
E.g. Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]

Notes:
- we can merge these in reverse where we merge from the ends
- note that there might be some elements leftover in nums2 so we have to append the rest
  of those if not appended yet

Time complexity: O(m + n)
Auxiliary space: O(1)
"""

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        m -= 1
        n -= 1

        i = len(nums1) - 1

        while m >= 0 and n >= 0:

            if n < 0 or nums1[m] >= nums2[n]:
                nums1[i] = nums1[m]
                m -= 1
            else:
                nums1[i] = nums2[n]
                n -= 1
            i -= 1
        
        while n >= 0:
            nums1[i] = nums2[n]
            n -= 1
            i -= 1