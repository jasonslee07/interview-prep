"""
Problem:
there are n people in the town labled from 1-n
there is a town judge where everyone trusts the town judge (except the judge itself) and the
judge trusts nobody
we are given a trust list where each element is a [a,b] where person a trusts person b
find the town judge

Notes:
- the town judge is someone with n-1 indegree edges and 0 outdegree edges
- so go through the trust list and count the indegree and outdegree edges for everyone
- then we can easily find the town judge

Time complexity: O(n) where n is the size of trust
Auxiliary space: O(n) where n is the size of trust
"""

class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        
        if not trust and n == 1:
            return 1

        indeg = [0] * (n + 1)
        outdeg = [0] * (n + 1)


        for t in trust:

            outdeg[t[0]] += 1
            indeg[t[1]] += 1
        
        for i in range(len(indeg)):

            if outdeg[i] == 0 and indeg[i] == n - 1:
                return i
        
        return -1