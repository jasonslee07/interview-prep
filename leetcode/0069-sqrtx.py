"""
Problem:
return the square root of x without using square roots or exponents

Note:
- lets visualize an array of 1..x
- we can perform binary search on that to repeatedly cut in half
- if mid*mid > target, that means we need to go lower
- vice versa
- notice that at the end we return r
- this is because when our while loop breaks out, this means l > r
    - this means that l is the smallest integer that's too big
    - and r is the largest integer that's too small
    - we want r, since we are rounding down

Time complexity: O(lgx)
Auxiliary space: O(1)
"""

class Solution:
    def mySqrt(self, x: int) -> int:
        

        l = 1
        r = x

        while l <= r:

            m = (l + r) // 2

            # our guess is too big so go lower
            if m*m > x:
                r = m - 1
            elif m*m < x:
                l = m + 1
            else:
                return m
        
        return r