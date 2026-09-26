"""
Problem: 
given a range of numbers from 1 to n, you want to try to guess the correct number
an API, guess will be given where you can call it to see if your guess was too high or low
return the correct number

Notes:
- binary search
- there will always be a solution

Time complexity: O(lgn)
Auxiliary space: O(1)
"""

# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:

    
    def guessNumber(self, n: int) -> int:

        # this is just so it would not give me an error
        def guess(num: int) -> int:
          return num

        
        l = 1
        r = n

        while l <= r:

            m = (l + r) // 2

            if guess(m) < 0:
                r = m - 1
            elif guess(m) > 0:
                l = m + 1
            else:
                return m
        
        return l