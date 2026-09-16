"""
Problem:
given a string s, determine if it's a palindrome after deleting AT MOST one character
E.g. abba -> true
E.g. abca -> true
E.g. abc -> true

Notes:
- treat as a normal palindrome problem, but if we hit a case where the left and right pointers
don't match then we can split into subproblems and determine if the two possible substrings are
palindromes
- e.g. if i had abdbae then we notice that s[i] != s[j] in the beginning
so we split into subproblems/substrings of "bdbae" and "abdba" and determine if one of those
are palindromes. We see that "abdba" is a palindrome so this is true
- im pretty sure there's a way to do this in O(1) extra space where we just pass in the entire s
into the helper function and do some weird pointer manipulation

Time complexity: O(n) where n is the length of s
Auxiliary space: O(n) where n is the length of s
"""



class Solution:
    def validPalindrome(self, s: str) -> bool:
    
        def palindrome(substring : str) -> bool:

            i = 0
            j = len(substring) - 1

            while i < j:

                if substring[i] != substring[j]:
                    return False

                i += 1
                j -= 1
            
            return True
    
        l = 0
        r = len(s) - 1

        while l < r:

            if s[l] != s[r]:

                return palindrome(s[l:r]) or palindrome(s[l + 1: r + 1])
            
            l += 1
            r -= 1
        
        return True