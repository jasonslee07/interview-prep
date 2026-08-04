"""
Problem:
given a list of strings, return the longest common prefix.
e.g. "flower" and "flowing" the longest common prefix is "flow"

Notes:
- don't forget to check bounds

Time complexity: O(n * m) where n is the length of strs and m is the length of the shortest string in strs
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        for i in range(len(strs[0])):

            for j in range(1, len(strs)):
                
                if i >= len(strs[j]) or strs[j][i] != strs[j - 1][i]:
                    return strs[0][:i]
        
        return strs[0]