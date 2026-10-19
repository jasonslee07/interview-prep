"""
Problem:
given stock prices, return the max profit you can make
you buy on one day and sell on a future date

Notes:
- kadanes algo

Time complexity: O(n) where n is the size of prices
Auxiliary space: O(1)
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        i = 0
        res = 0

        for j in range(len(prices)):

            if prices[j] < prices[i]:
                i = j
            
            res = max(res, prices[j] - prices[i])

        return res