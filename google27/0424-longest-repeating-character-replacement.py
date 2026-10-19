"""
Problem:
given a string of only upper case characters, return the longest substring of same characters
where we're allowed k replacements
E.g. Input: s = "AABABBA", k = 1
Output: 4

Notes:
- we cna use sliding window
- we will have a hashmap that maps the char -> count in the window
- we always want to try to have the window be all of the most frequent char
    - e.g. ABAA, we want it to be AAAA
- notice that the length of window - most frequency char = chars we need to replace
- so if that is greater than k, then we need to shrink window

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        m = {}
        i = 0
        res = 0

        for j in range(len(s)):

            m[s[j]] = m.get(s[j], 0) + 1

            # find the most frequent key in window
            count = 0
            for key in m:
                count = max(count, m[key])
            
            # we need to decrease window
            while j - i + 1 - count > k:
                
                m[s[i]] -= 1
                i += 1
                for key in m:
                    count = max(count, m[key])
            
            res = max(res, j - i + 1)

        return res