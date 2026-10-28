"""
Problem:
given two strings, s and t, determine if they are anagrams of each other
an anagram just means all characters of s can be rearranged to form t

Notes:
- use a hashmap to count the occurences of each character in both strings
- the counts should be the same

Time complexity: O(n) where n is the length of s (or t, doesn't really matter)
Auxiliary space: O(1)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        m = {}

        for i in range(len(s)):
            m[s[i]] = m.get(s[i], 0) + 1
            m[t[i]] = m.get(t[i], 0) - 1
        
        for key in m:
            if m[key] != 0:
                return False
        
        return True