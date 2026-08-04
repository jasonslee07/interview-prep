"""
Problem:
return true of s and t are anagrams of each other
An anagram is when the letters can be rearranged to form the other word

Notes:
- can also use a hashmap
- remember that ord() gets the ascii value of the character and "a" starts at 97
- remember that there are 26 letters in the alphabet...

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        alpha = [0] * 26

        for i in range(len(s)):
            alpha[ord(s[i]) - 97] += 1
            alpha[ord(t[i]) - 97] -= 1

        for freq in alpha:
            if freq != 0:
                return False
        
        return True