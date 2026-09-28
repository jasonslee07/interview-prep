"""
Problem:
given a list of nums, and integer k, we want to split nums into k subarrays
return the minimized largest sum of these subarrays

E.g.Input: nums = [7,2,5,10,8], k = 2
Output: 18
Explanation: There are four ways to split nums into two subarrays.
The best way is to split it into [7,2,5] and [10,8], where the largest sum among the two subarrays is only 18.

Notes:
- this is like koko eating bananas
- we will have binary search where our range is the subarray sum
    - we can notice that the min subarray sum we can have is the max element in the array, so we set this to left
    - we notice that the max subarray sum we can have is the sum of all elements in the array, so we set this to right
- perform binary search and at each iteration, calculate the number of subarrays needed for the current proposed subarray sum
- if this # of subarrays needed <= k, then we should try searching for a lower min subarray sum

Time complexity: O(nlgk) where n is the length of nums and k is the sum of the elements in nums 
Auxiliary space: O(1)
"""

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        

        # koko eating bananas
        l = 0
        r = 0

        for num in nums:
            l = max(l, num)
            r += num

        res = r
        while l <= r:

            m = (l + r) // 2

            kCur = 1
            s = 0
            # calculate how many subarrays needed
            for num in nums:
                s += num
                if s > m:
                    s = num
                    kCur += 1


            # we can try having lower sum
            if kCur <= k:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1

        return res