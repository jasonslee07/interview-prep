"""
Problem:
given two strings s and t, determine if they are anagrams of each other

Notes:
- s is an anagram of t if the letters of s can be rearranged to form t
- we can use a hashmap to store the freq of each char
- when we process a char of s, we will increment
- when we process a char of t, we will decrement
- at the end, if all values in our hashmap is 0, then that means every letter count
  in s and t are the same => anagram
- in the beginning, don't forget to check if len(s) is equal to len(t)

Time complexity: O(n) where n is the length of s (or t)
Auxiliary space: O(1)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        count = {}

        for i in range(len(s)):

            count[s[i]] = count.get(s[i], 0) + 1
            count[t[i]] = count.get(t[i], 0) - 1

        for key in count:
            if count[key] != 0:
                return False

        return True