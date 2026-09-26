"""
Problem:
given list of nums, find the k closest elements to x
An integer a is closer to x than an integer b if:

|a - x| < |b - x|, or
|a - x| == |b - x| and a < b

E.g. Input: arr = [1,2,3,4,5], k = 4, x = 3
Output: [1,2,3,4]


Notes:
- my approach was to first find the closest element to x, and then we have two pointers extending outwards
- i did a linear search, but this can be optimized by doing binary search
- this problem pmo

Time complexity:
- O(nk) where n is the length of arr

Auxiliary space:
O(1)
"""

import List
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        i = 0

        # gets us to the closest position to x
        while i < len(arr) - 1 and (arr[i + 1] == arr[i] or abs(arr[i + 1] - x) < abs(arr[i] - x)):
            i += 1

        print(i)
        j = i
        while i >= 1 and j < len(arr) - 1 and j - i + 1 < k:

            if abs(arr[i - 1] - x) <= abs(arr[j + 1] - x):
                i -= 1
            else:
                j += 1

        if i == 0:
            while j - i + 1 < k:
                j += 1
        if j == len(arr) - 1:
            while j - i + 1 < k:
                i -= 1


        res = []

        while i <= j:
            res.append(arr[i])
            i += 1
        
        return res