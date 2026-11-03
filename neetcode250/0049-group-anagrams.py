"""
Problem:
given a list of strings, we want to group all anagrams together
e.g. Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Notes:
- we can use a hashmap where the key is the character array
  and the value is a list of associated anagrams
- we see that two strings are anagrams of each other if their character count arrays are equal
- note that another way to do this is to have the key be the sorted string, but then we would have
  to do nlgn for each string

Time complexity: O(n*m) where n is the # of strings and m is the average length of a string
Auxiliary space: O(n) where n is the # of strings
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        m = {}

        
        for s in strs:

            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            
            tup = tuple(count)

            if tup in m:
                m[tup].append(s)
            else:
                m[tup] = [s]
        
        res = []

        for key in m:
            res.append(m[key])
        
        return res