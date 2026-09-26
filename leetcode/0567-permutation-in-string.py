"""
Problem:
given two strings, s1 and s2, determine if there's any substring in s2 that's a
permutation (anagram) of s1

E.g. s1 = "ab", s2 = "cdbay" --> true

Notes:
- lets have a hashmap to store the count of each character in s1
- and then lets have another hashmap which will keep track of the counts of the characters
  in our window
- we will do a sliding window on s2
- we extend our window if everything in that window is in s1
- we shrink our window if there's a character in the window thats not in s1
  or if there's too many of a character in the window compared to the frequency of the character in s1
- note that whenever we reset our window, we reset our hashmap
- note that the auxiliary space is constant since both of our hashmaps will have at most 26 keys

Time complexity: O(n + m) where n is the length of s1 and m is the length of s2
Auxiliary space: O(1)
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        m = {}

        for i in range(len(s1)):
            m[s1[i]] = m.get(s1[i], 0) + 1


        winM = {}

        i = 0
        j = 0

        while j < len(s2):
            
            if s2[j] in m:
                winM[s2[j]] = winM.get(s2[j], 0) + 1


                while winM[s2[j]] > m[s2[j]]:

                    winM[s2[i]] -= 1
                    i += 1
                else:

                    j += 1

                    if j - i == len(s1):
                        return True

            else:
                j += 1
                i = j
                winM = {}
        
        return False