"""
Problem:
given a string, s, determine how many palindrome substrings there are

Notes:
- we go through each position of s, and at each position, we treat that as the center of our
  palindrome
- we then expand outwards
- we have to handle even and odd cases so for even cases we will set j to center + 1 instead of 
  just center

Time complexity: O(n^2) where n is the size of s
Auxiliary space: O(1)
"""

class Solution:
    def countSubstrings(self, s: str) -> int:
        
        palindromes = 0
        for center in range(len(s)):

            i = center
            j = center

            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
                palindromes += 1

            i = center
            j = center + 1

            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
                palindromes += 1
        
        return palindromes