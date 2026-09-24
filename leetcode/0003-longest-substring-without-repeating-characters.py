"""
Problem:
given a string s, return the length of the longest substring with no duplicate characters inside it
E.g. Input: s = "abcabcbb"
Output: 3

Notes:
- use a set to track the current characters in our window
- have two pointers i and j, where i represents the left pointer of window and j is right pointer of window
- when element at j is already in set, we will continuouly shrink our window until its not in there
- note that its j - i + 1 since its inclusive

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        window = set()
        i = 0
        j = 0
        res = 0

        while j < len(s):

            while s[j] in window:
                window.remove(s[i])
                i += 1
            
            window.add(s[j])
            res = max(res, j - i + 1)
            j += 1

        return res