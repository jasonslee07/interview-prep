"""
Problem:
Given a list of words, group all the anagrams together
e.g. 
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
An anagram is when a word's letters can be rearranged to form another word

Notes:
- the most optimized way is to use a character frequency array as the key in the hashmap
- there is also another way where the key can instead be the sorted string of characters of the anagram
  but this would be O(n mlgm) where n is the length of strs and m is the max length of string in strs
- lists aren't hashable in python so you need to put it in a tuple, which are hashable
- use ord() to get the ascii value of the character and remember that 'a' is 97

Time complexity: O(n·m) where n is length of strs and m is the length of the longest string in strs
Auxiliary space: O(n) where n is the length of strs
"""

from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        m = {}

        for i in range(len(strs)):

            freq = [0] * 26

            for c in strs[i]:
                freq[ord(c) - 97] += 1

            if tuple(freq) in m:
                m[tuple(freq)].append(strs[i])
            else:
                m[tuple(freq)] = [strs[i]]
        
        res = []

        for key in m:
            res.append(m[key])

        return res