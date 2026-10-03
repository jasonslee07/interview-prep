"""
Problem:
we are given a list of lists where each inner list represents a relationship of trust
we are trying to find the town judge who everyone trusts but the town judge trusts no one
find the town judge
so if i have [[1,3],[2,3,]], this means that 1 trusts 3 and 2 trusts 3

E.g. Input: n = 3, trust = [[1,3],[2,3]]
Output: 3

Notes:
- we can think of this like a directed graph problem
- we are trying to find the node that has n - 1 edges going into it and 0 edges going out of it
- we can create an array of size n + 1, and then traverse through trust, and everytime
  an edge goes out of a node, we decrement that node, and everytime an edge goes in a node, we
  increment that node
- at the end, the element that has a value of n - 1 is the town judge

Time complexity: O(m + n) where m is the size of trust
Auxiliary space: O(n)
"""


class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        
        if n == 1:
            return 1

        nums = [0] * (n + 1)

        for i in range(len(trust)):

            nums[trust[i][0]] -= 1
            nums[trust[i][1]] += 1

        for i in range(len(nums)):
            if nums[i] == n - 1:
                return i

        return -1