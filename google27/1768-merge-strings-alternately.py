"""
Problem:
given two strings word1 and word2, merge them alternatively
if one is longer than the pother then when we reach the end of the shorter word just append
the rest of the longer word
E.g. Input: word1 = "ab", word2 = "pqrs"
Output: "apbqrs"

Notes:
- just use a pointer to go thorugh word1 and word2
- then we will have two more while loops to append any extra chars (at most only one will execute)
- join everything at the end (don't do string concatenation since it's inefficient)

Time complexity: O(n) where n is the length of the longer word
Auxiliary space: O(n + m) where n is the length of word1 and m is the length of word2
"""

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        res = []
        i = 0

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