"""
Problem:
given a list of nums, we want to sort it and then return it

Notes:
- use merge sort for O(nlgn)
- first step is the divide everything
    - base case is when the size of the subarray is 1
- we then merge everything together

Time complexity: O(nlgn) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        
        def mergeSort(start, end):

            if start == end:
                return

            mid = (start + end) // 2

            mergeSort(start, mid)
            mergeSort(mid + 1, end)

            merge(start, mid, mid + 1, end)

        def merge(start1, end1, start2, end2):

            tmp = [0] * (end2 - start1 + 1)

            i = start1
            j = start2
            k = 0

            while i <= end1 and j <= end2:

                if nums[i] <= nums[j]:
                    tmp[k] = nums[i]
                    i += 1
                else:
                    tmp[k] = nums[j]
                    j += 1
                k += 1
            
            while i <= end1:
                tmp[k] = nums[i]
                k += 1
                i += 1
            
            while j <= end2:
                tmp[k] = nums[j]
                k += 1
                j += 1
            

            i = start1
            k = 0

            while i <= end2:
                nums[i] = tmp[k]
                i += 1
                k += 1
        
        mergeSort(0, len(nums) - 1)
        return nums