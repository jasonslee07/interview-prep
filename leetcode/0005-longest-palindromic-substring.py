"""
Problem:
given a string s, find the longest substring in s that's a palindrome

Notes:
- we iterate over s, and at each position, we treat it as the center, and then we try
  expanding outwards
- we need to handle two cases for each position, odds and evens

Time complexity: O(n^2) where n is the size of s
Auxiliary space: O(1)
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        res = ""
        for center in range(len(s)):

            i = center
            j = center

            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
            
            i += 1
            j -= 1
            if j - i + 1 > len(res):
                res = s[i: j + 1]
            
            i = center
            j = center + 1
            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
            
            i += 1
            j -= 1
            if j - i + 1 > len(res):
                res = s[i: j + 1]
        return res