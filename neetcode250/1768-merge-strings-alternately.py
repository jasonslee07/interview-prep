"""
Problem:
given two strings, word1 and word2, merge them alternately and if one is longer than
the other then just fill in the rest of that longer string at the end

e.g. Input: word1 = "ab", word2 = "pqrs"
Output: "apbqrs"

Notes:
- just have a pointer that goes to the end of the shorter string
  and then we add on whatever is left
- note that only one of the two while loops will actually run

Time complexity: O(max(n,m)) where n and m are the lengths of word1 and word2 respectively
Auxiliary space: O(n + m) where n and m are the lengths of word1 and word2 respectively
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