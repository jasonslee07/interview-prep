"""
Problem:
given an integer n and k, return all possibly combinations of n choose k
E.g. Input: n = 4, k = 2
Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
Explanation: There are 4 choose 2 = 6 total combinations.
Note that combinations are unordered, i.e., [1,2] and [2,1] are considered to be the same combination.

Notes:
- at each step of the decision tree, we decide whether we want to include that number or not
- once the length of our cur array is k, we can then add it to res

Time complexity: O(k*2^k)
Auxiliary space: O(k*2^k)
"""

class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        

        res = []
        cur = []

        def dfs(i):

            if len(cur) == k:
                res.append(cur.copy())
                return
            if i > n:
                return
            

            # include the number i
            cur.append(i)
            dfs(i + 1)

            # don't include the number i
            cur.pop()
            dfs(i + 1)

        dfs(1)
        return res