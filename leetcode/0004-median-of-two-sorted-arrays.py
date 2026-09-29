"""
Problem:
given two sorted arrays, return the median if we were to combine those two arrays

Notes:
- this is my least favorite problem
- i still dont understand
- wtf

Time complexity: O(lgn)
Auxiliary space: O(1)
"""

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
    
        size = len(nums1) + len(nums2)
        half = size // 2

        if len(nums1) < len(nums2):
            nums1, nums2 = nums2, nums1
        l = 0
        r = len(nums2) - 1

        while True:

            m = (l + r) // 2
            
            a = half - (m + 1) - 1
            b = m
            aLeft = nums1[a] if a >= 0 else float("-infinity")
            aRight = nums1[a + 1] if a + 1 < len(nums1) else float("infinity")

            bLeft = nums2[b] if b >= 0 else float("-infinity")
            bRight = nums2[b + 1] if b + 1 < len(nums2) else float("infinity")

            if bLeft <= aRight and aLeft <= bRight:

                # even therefore, return average
                if size % 2 == 0:
                    return (max(aLeft, bLeft) + min(aRight, bRight)) / 2
                else:
                    return min(aRight, bRight)
            
            if aLeft > bRight:
                l = m + 1
            else:
                r = m - 1
                

        return 0