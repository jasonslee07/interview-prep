"""
Problem:
given a string s and a word dictionary, return true if s can be broken up into words
that are all in the dictionary

Notes:
- think of this as a DP problem (top bottom)
- so we start at the position after the end of the word and we mark that as true
- we traverse through from top to bottom, and for each spot we will check if there's a word
  in the dictionary that will match the spot we're currently at
- if there is a match, then we set dp[i] to dp[i + len(word)]

Time complexity: O(n*m) where n is the size of s and m is the size of wordDict
Auxiliary space O(n) where n is the size of s
"""

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        
        dp = [False] * (len(s) + 1)
        dp[-1] = True

        for i in range(len(s) - 1, -1, -1):

            for word in wordDict:

                if i+len(word) <= len(s) and s[i:i+len(word)] == word:
                    dp[i] = dp[i + len(word)]

                    if dp[i]:
                        break
        
        return dp[0]