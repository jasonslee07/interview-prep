"""
Problem:
Given a alien alphabet, order, determine if the words in "words" are in alphabetical order
note that an empty letter is considered less than a letter

Notes:
- store the value of each letter in a hashmap
- then go through all the words and for each word pair, check all the letters
- if the current j is equal to the next word length, then that means the current word is longer
  than the next word (and also all the prev characters so far are the same) which means its not
  in alphabetical order

Time complexity: O(n * m) where n is the # of words and m is the average length of a word
Auxiliary space: O(1)
"""

class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        
        m = {}

        for i in range(len(order)):
            m[order[i]] = i

        # going through all the words
        for i in range(len(words) - 1):

            # going through all the letters
            for j in range(len(words[i])):
                
                if j == len(words[i + 1]):
                    return False
                if words[i][j] != words[i + 1][j]:

                    if m[words[i][j]] > m[words[i + 1][j]]:
                        return False
                    break
        return True