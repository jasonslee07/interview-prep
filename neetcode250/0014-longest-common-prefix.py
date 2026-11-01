"""
Problem:
find the longest common prefix among the strings in strs
E.g. Input: strs = ["flower","flow","flight"]
Output: "fl"

Notes:
- go through all the letters of the first string
- and for each letter, check to see if all the other string's corresponding letter matches

Time complexity: O(n*m) where n is the # of strings and m is the min length string
Auxiliary space: O(1)
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
        for i in range(len(strs[0])):

            for j in range(1, len(strs)):

                if i == len(strs[j]) or strs[j][i] != strs[0][i]:
                    return strs[0][:i]
        
        return strs[0]