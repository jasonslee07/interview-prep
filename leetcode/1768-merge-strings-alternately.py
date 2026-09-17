"""
Problem:
given 2 strings, merge them alternatively, starting with the first string
if one is longer than the other, then at the end, just append the rest of that longer string
e.g. word1="abc" word2="ijkxyz"
res = "aibjckxyz"

Notes:
- just have one pointer that moves through both strings until one of them goes out of bounds
- then just add the rest 
- similar to merge sort when merging

Time complexity: O(n) where n is the length of the longer string
Auxiliary space: O(n + m) where n is the length of word1 and m is the length of word2
"""

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        
        i = 0
        res = []

        while i < len(word1) and i < len(word2):

            res.append(word1[i])
            res.append(word2[i])

            i += 1
        
        while i < len(word1):
            res.append(word1[i])
            i += 1
        while i < len(word2):
            res.append(word2[i])
            i += 1

        return "".join(res)