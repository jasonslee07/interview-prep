"""
Problem:
determine if the string s is a palindrome after deleting AT MOST one character from ti

Notes:
- we can just do the normal palindrome two pointer approach
- but when we come across two characters that don't match
  we will go into two subproblems to see if either we remove the left character
  or right character, one of those might be a palindrome

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def validPalindrome(self, s: str) -> bool:


        def isPalindrome(s):

            i = 0
            j = len(s) - 1

            while i < j:

                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1

            return True
        

        i = 0
        j = len(s) - 1

        while i < j:

            if s[i] != s[j]:
                return isPalindrome(s[i:j]) or isPalindrome(s[i + 1: j + 1])

            i += 1
            j -= 1
            
        return True