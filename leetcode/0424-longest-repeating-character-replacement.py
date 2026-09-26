"""
Problem:
given a string of upper case chars, return the longest substring of uniform characters and you're
allowed at most k replacements

E.g. Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".

Notes:
- we can use a sliding window approach
- we will have a hashmap that keeps track of the frequency of each char in our window
- at each step, we will see if the (window size - most frequent character) is less than or equal to k
    - the reason this is is because the window size - most frequent char will give us the # of 
    chars we need to replace, and if this number is less than or equal to k, then we're good
- otherwise we have to shrink our window
- notice that we have if j >= len(s): return res
    - the reason we don't have to keep checking, and we can just return is because we're looking
      for the LONGEST substring. The only other thing we can do is shrink our window, but that's
      not gonna give us any better res, so therefore we can just return the res we already have

Time complexity: O(n) where n is the length of n
Auxiliary space: O(1)
"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        winM = {s[0]: 1}
        i = 0
        j = 0
        res = 0

        while j < len(s):
            
            most = 0
            for key in winM:
                most = max(most, winM[key])
            
            if j - i + 1 - most <= k:
                res = max(res, j - i + 1)
                j += 1

                if j >= len(s):
                    return res
                winM[s[j]] = winM.get(s[j], 0) + 1
            else:
                winM[s[i]] -= 1
                i += 1
        
        return res