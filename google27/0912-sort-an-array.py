"""
Problem:
given a list of nums, sort it

Notes:
- use merge sort
- first step is the divide part so we keep dividing and the base case is when our length is 1
- second step is the conquer part so we merge the two halves together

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

            res = [0] * (end2 - start1 + 1)

            i = start1
            j = start2
            k = 0

            while i <= end1 and j <= end2:
                
                if nums[i] < nums[j]:
                    res[k] = nums[i]
                    i += 1
                else:
                    res[k] = nums[j]
                    j += 1
                k += 1
            
            while i <= end1:

                res[k] = nums[i]
                i += 1
                k += 1
            
            while j <= end2:
                res[k] = nums[j]
                j += 1
                k += 1
            
            i = start1

            for x in range(len(res)):

                nums[i] = res[x]
                i += 1
            

        mergeSort(0, len(nums) - 1)
        return nums