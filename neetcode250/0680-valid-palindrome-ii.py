"""
Problem:
given a string, determine if it is a valid palindrome after deleting at most one character
e.g.Input: s = "aba"
Output: true

e.g. Input: s = "abca"
Output: true

Notes:
- we treat it as like a normal palindrome problem at first, but when we reach a
  i and j character that does not match, we know that we can delete at most one character
  so this means we should try deleting the i character and then try deleting the j
  character. this basically breaks down to two subproblems where we check the inner
  palindrome twice (one with the i character not included and one with the j character
  not included)

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def palindrome(l,r):

            while l < r:

                if s[l] != s[r]:
                    return False
                
                l += 1
                r -= 1

            return True

        i = 0
        j = len(s) - 1


        while i < j:

            if s[i] != s[j]:
                return palindrome(i + 1, j) or palindrome(i, j - 1)
            
            i += 1
            j -= 1
        
        return True