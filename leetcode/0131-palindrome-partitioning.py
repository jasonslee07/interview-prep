"""
Problem:
given a string, return all partitions where the substrings of those partitions are palindromes

Notes:
- this problem makes no sense fml

"""


class Solution:
    def partition(self, s: str) -> list[list[str]]:
        
        res = []
        partition = []

        def isPalin(s, i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        def backtrack(i):

            if i == len(s):
                res.append(partition.copy())
                return

            for j in range(i, len(s)):

                if isPalin(s, i, j):
                    partition.append(s[i:j+1])
                    backtrack(j + 1)
                    partition.pop()

        backtrack(0)
        return res