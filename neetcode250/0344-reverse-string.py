"""
Problem:
given a string s, represented as a list of single character strings
reverse the string s in place

Notes:
- use two pointers, one at the beginning and one at the end
- we swap the characters at each pointer and then move the pointers closer together

Time complexity: O(n) where n is the size of s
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

            tmp = s[i]
            s[i] = s[j]
            s[j] = tmp

            i += 1
            j -= 1