"""
Problem:
given two strings s1 and s2, determine if there's any substring in s2 that's a 
permutation of s1
permutation in this context is just another way of saying anagram

Notes:
- we can do a sliding window approach over s2
- we will have 2 freq character arrays, one for s1 and one for our window
- at each window, we will check if the 2 char arrays are the same

Time complexity: O(n + m) where n is the length of s1 and m is the length of s2
Auxiliary space: O(1)
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        m = [0] * 26
        win = [0] * 26

        for c in s1:
            m[ord(c) - ord("a")] += 1
        
        k = len(s1)
        i = 0

        for j in range(len(s2)):

            if j - i + 1 > k:
                win[ord(s2[i]) - ord("a")] -= 1
                i += 1
                
            win[ord(s2[j]) - ord("a")] += 1

            if m == win:
                return True
        
        return False