"""
Problem:
given a list of prices where each price represents the stock price of the ith day, we want to determine
the max profit we can make
we can make multiple transactions

Notes:
- notice that we always want to buy/sell when the price goes up for a given day
  it doesn't matter if it goes up later in the future, because we can make multiple transactions
  i.e. every increment will be greater than or equal to the most optimzed single transaction

Time complexity: O(n) where n is the size of prices
Auxiliary space: O(1) where n is the size of prices
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        res = 0

        for i in range(len(prices) - 1):

            if prices[i + 1] > prices[i]:
                res += prices[i + 1] - prices[i]

        return res