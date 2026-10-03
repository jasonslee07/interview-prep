"""
Problem:
there are n steps, and at each step you can either take 1 or 2 steps up
determine how many ways there are to reach n steps

Notes:
- use dp
- we compute how many ways there are to reach 1 and 2 steps as a base case
- then for every step after that, its simply just how many ways to reach i-1 steps and
  how many ways to reach n-2 steps (its n-1 and n-2 since its take 1 or 2 steps at each step)

Time complexity: O(n)
Auxiliary space: O(n)
"""

class Solution:
    def climbStairs(self, n: int) -> int:
        
        if n < 2:
            return n

        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2

        for i in range(3, len(dp)):
            dp[i] = dp[i - 1] + dp[i - 2]
        
        return dp[-1]