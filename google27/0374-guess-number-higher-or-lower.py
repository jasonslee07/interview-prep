"""
Problem:
we need to find the picked number between 1 and n
we can make calls to the API guess which returns
-1 if guess is higher than picked num
1 if guess is lower than picked num
0 if guess is picked num

Notes:
- do binary search on 1...n

Time complexity: O(lgn)
Auxiliary space: O(1)
"""

# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
def guess(num: int) -> int:
    return 0

class Solution:
    def guessNumber(self, n: int) -> int:
        

        l = 0
        r = n

        while l <= r:

            mid = (l + r) // 2
            g = guess(mid)

            if g < 0:
                r = mid - 1
            elif g > 0:
                l = mid + 1
            else:
                return mid