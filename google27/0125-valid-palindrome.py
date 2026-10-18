"""
Problem:
given a string s, after converting it to all lowercase and ignoring
non alphanumeric characters, determine if it's a palindrome
A palindrome is a string that is the same when read backwards and forwards

Notes:
- use two pointers
- first convert string to lowercase 
- is isalnum to determine if alphanumeric

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1) 
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.lower()

        i = 0
        j = len(s) - 1

        while i < j:

            if not s[i].isalnum():
                i += 1
            elif not s[j].isalnum():
                j -= 1
            elif s[i] != s[j]:

                print(s[i])
                print(s[j])
                return False
            else:
                i += 1
                j -= 1
        
        return True