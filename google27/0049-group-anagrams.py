"""
Problem:
given a list of strs, group all anagrams together
w1 is an anagram of w2 if the letters of w1 can be rearranged to form w2
E.g. Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Notes:
- we can use a hashmap where the key will be a frequency array and the value
  will be a list of all anagrams
- another way to do this problem is to have the keys be the sorted string
  of an anagram; however, this would be nlgn for each string processed
- in python, arrays arent hashable so we wrap it in a tuple

Time complexity: O(n*m) where n is the size of strs and m is the size of the longest string in strs
Auxiliary space: O(n) where n is the size of strs
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        m = {}

        for s in strs:

            count = [0] * 26

            for c in s:
                count[ord(c) - ord("a")] += 1
            
            t = tuple(count)

            if t in m:
                m[t].append(s)
            else:
                m[t] = [s]
        
        res = []

        for key in m:
            res.append(m[key])
        return res