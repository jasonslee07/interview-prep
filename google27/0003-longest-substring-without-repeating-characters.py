"""
Problem:
given a string s, find the longest substring of s
with no duplicate characters

Notes:
- sliding window
- have hashset to keep track of characters in window
- when we extend our window and come across a char that's in our set
  we keep shrinking our window until that char isn't in the window anymore

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        window = set()
        res = 0
        i = 0

        for j in range(len(s)):

            while s[j] in window:
                window.remove(s[i])
                i += 1
            
            window.add(s[j])
            res = max(res, j - i + 1)

        return res