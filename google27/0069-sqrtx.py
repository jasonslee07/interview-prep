"""
Problem:
without using ** or sqrt() in python, determine the sqrt of x rounded down
E.g. sqrt(8) = 2

Notes:
- use binary search on the range 1...x
- when the loop terminates, our answer is guaranteed to be r
- this is because when the loop terminates that means r > l
- l in this case will be the smallest integer larger than target
- and r will be the largest integer smaller than target
- we want the largest integer smaller than target since we're rounding down 

Time complexity: O(lgx)
Auxiliary space: O(1)
"""

class Solution:
    def mySqrt(self, x: int) -> int:
        
        l = 1
        r = x

        while l <= r:

            m = (l + r) // 2

            if m*m < x:
                l = m + 1
            elif m*m > x:
                r = m - 1
            else:
                return m
        
        return r