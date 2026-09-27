"""
Problem:
- given a string s and string t, return the smallest substring in s s.t. all characters in t
  are present in the substring
E.g. Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.

Notes:
- we can have two hashmaps, one to track the frequency of characters in t
  and then another to track frequency of characters in s
- note that since we don't care about characters not in t, our keys in the s hashmap will only
  contain characters in t
- we will perform a sliding window on s where we extend our window if we have less than what we need
- and we shrink our window if we have more than what we need
- we will have two vars, have and need which will represent what keys we have and need
- each time we increment a key in winMap, we have to check if it is equal to the corresponding
  key in tMap. if it is, then we can increment "have"
- if we have what we need, then we will store the res of the window, and then we will keep decrementing
  until we no longer have what we need

Time complexity: O(n + m) where n is the length of t and m is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(t) > len(s):
            return ""

        tMap = {}
        winMap = {}

        # get the freq of each char in t
        for i in range(len(t)):
            tMap[t[i]] = tMap.get(t[i], 0) + 1
            winMap[t[i]] = 0

        
        i = 0
        res = ""
        have = 0
        need = len(tMap)

        for j in range(len(s)):
            

            if s[j] in winMap:

                winMap[s[j]] += 1

                if winMap[s[j]] == tMap[s[j]]:
                    have += 1
            
            # print(have)
            while have == need:

                if j - i + 1 < len(res) or res == "":
                    res = s[i:j + 1]

                if s[i] in winMap:
                    winMap[s[i]] -= 1
                
                    if winMap[s[i]] < tMap[s[i]]:
                        have -= 1
                
                i += 1

        return res