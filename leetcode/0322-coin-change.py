"""
Problem:
given an amount, and a list of coins, return the minimum number of coins needed to make
that amount

Notes:
- we can use dp
- we will calculate the min number of coins from 0 to amount
- for each amount in the dp, we will go through all the coins and get the minimum amount
  if we had used that coin
    - so dp[i - coin] + 1
- if a combination of coins doesn't exist, then we mark it as inf

Time complexity: O(n*c) where n is the amount and c is number of coins
Auxiliary space: O(n) where n is the amount
"""

import List
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp = [0] * (amount + 1)
        dp[0] = 0
        
        for i in range(1, len(dp)):

            howMany = float("infinity")

            for coin in coins:
                
                if i - coin >= 0 and dp[i-coin] != float("infinity"):
                    howMany = min(dp[i - coin] + 1, howMany)
            
            if howMany == float("infinity"):
                dp[i] = float("infinity")
            else:
                dp[i] = howMany
        
        return dp[-1] if dp[-1] != float("infinity") else -1