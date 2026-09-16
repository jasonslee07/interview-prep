"""
Problem:
given string s, determine if it's a palindrome after removing all spaces and non-alphanumeric characters

Notes:
- can use isalnum() to determine if alphanumeric but that might be cheating
- use two pointers
    - will have to move the left pointer until it's at alphanumeric character. same for right pointer
- technically this is O(n) auxiliary space because of the s = s.lower()
    - there's a way to do this in O(1) extra space, but I'm too lazy right now
- might be useful to also instead create my own alphanumeric function

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.lower()

        i = 0
        j = len(s) - 1

        while i < j:

            if (('0' <= s[i] and s[i] <= '9') or ('a' <= s[i] and s[i] <= 'z')) and (('0' <= s[j] and s[j] <= '9') or ('a' <= s[j] and s[j] <= 'z')):

                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
                
            else:
                if not ('0' <= s[i] and s[i] <= '9') and not ('a' <= s[i] and s[i] <= 'z'):
                    i += 1
                if not ('0' <= s[j] and s[j] <= '9') and not ('a' <= s[j] and s[j] <= 'z'):
                    j -= 1
            
        return True