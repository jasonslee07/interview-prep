"""
Problem:
- given array of nums, sort it

Notes:
- used merge sort here, but can also use other sorting methods that are nlgn

Time complexity: O(nlgn) where n is the length of nums
Auxiliary space: O(n) where n is the length of nums
"""

from typing import List

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:


        def mergeSort(arr : List[int], start : int, end : int):

            if start >= end:
                return 
            mid = (start + end) // 2
            mergeSort(arr, start, mid)
            mergeSort(arr, mid + 1, end)
            merge(arr, start, mid, mid + 1, end)

        def merge(arr : List[int], start1 : int, end1 : int, start2 : int, end2 : int):


            temp = [0] * (end2 - start1 + 1)

            i = start1
            j = start2
            k = 0

            while i <= end1 and j <= end2:

                if arr[i] <= arr[j]:
                    temp[k] = arr[i]
                    i += 1
                else:
                    temp[k] = arr[j]
                    j += 1
                
                k += 1
            
            while i <= end1:
                temp[k] = arr[i]
                k += 1
                i += 1
            while j <= end2:
                temp[k] = arr[j]
                k += 1
                j += 1
            
            k = 0
            i = start1

            while i <= end2:

                arr[i] = temp[k]
                k += 1
                i += 1
        
        mergeSort(nums, 0, len(nums) - 1)
        return nums