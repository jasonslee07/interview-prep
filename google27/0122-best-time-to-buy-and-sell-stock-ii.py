"""
Problem:
given a list of prices where each price represents the stock price of a given day, determine
the max amount of money you can make from buying and selling stocks
you can buy and sell multiple stocks but you can hold at most one stock at a time

Notes:
- notice that we should just buy and sell everytime prices goes up

Time complexity: O(n) where n is the size of prices
Auxiliary space: O(1)
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        

        res = 0

        for i in range(len(prices) - 1):

            if prices[i + 1] > prices[i]:
                res += prices[i + 1] - prices[i]

        return res