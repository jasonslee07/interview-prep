"""
Problem:
determine if the following string as a palindrome after removing all
nonalphanumeric characters and ignoring the case of characters
a palindrome is when the string can be read forward and backward and its the same
e.g. Input: s = "A man, a plan, a canal: Panama"
Output: true

Notes:
- use two pointers
- at each iteration, we move i until we get to an alphanumeric character
  we do the same with j
  we then check if the lowercase version of the character (can also do uppercase) at
  i and j are matching. if they aren't then we can return false
- use alnum() to determine if a character is an alphanumeric character
- use .lower() to convert a string to lowercase

Time complexity: O(n) where n is the length of s
Auxiliary space: O(1)
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        i = 0
        j = len(s) - 1

        while i < j:


            while i < j and not s[i].isalnum():
                i += 1
            
            while i < j and not s[j].isalnum():
                j -= 1
            
            if s[i].lower() != s[j].lower():
                return False
            
            i += 1
            j -= 1

        return True