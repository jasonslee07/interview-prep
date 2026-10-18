"""
Problem:
given a string represented in a list, reverse the string
E.g. Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

Notes:
- use two pointers

Time complexity: O(n) where n is the length of the string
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