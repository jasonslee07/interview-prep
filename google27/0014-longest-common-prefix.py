"""
Problem:
- given a list of strings, return the longest common prefix
E.g. Input: strs = ["flower","flow","flight"]
Output: "fl"

Notes:
- iterate through every character of the first string and for each index, iterate
  through every word in strs to see if they all match

Time complexity: O(n*m) where n is the length of the shortest string in strs and m is
                 the # of strings in strs
Auxiliary space: O(1)
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
        for i in range(len(strs[0])):

            for j in range(1, len(strs)):
                
            
                if i == len(strs[j]) or strs[j][i] != strs[j - 1][i]:
                    return strs[0][:i]
        
        return strs[0]