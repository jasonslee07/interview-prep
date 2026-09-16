"""
Problem:
given an array that represents a whole string, reverse it
e.g. s=["h","e","l","l","o"]
reverse it so that it would be
reversed = ["o","l","l","e","h"]

Notes:
- use two pointers, one at beginning and one at end
- those two pointers converge to the middle, and at each iteration we just swap

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        

        i = 0
        j = len(s) - 1

        while i < j:

            temp = s[i]
            s[i] = s[j]
            s[j] = temp

            i += 1
            j -= 1