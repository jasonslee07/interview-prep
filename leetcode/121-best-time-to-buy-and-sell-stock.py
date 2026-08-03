"""
Problem:
Given an array of prices where each element is the price of the stock on that day
return the max profit you can make by selling and buying exactly one stock
You first have to buy and a stock and then sell it somewhere in the future

Notes:
- use kadanes algorithm to achieve O(n) time complexity
- can also solve this using 2 pointer where left is buy and right is sell

Time complexity: O(n) where n is length of prices
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        res = 0
        locMax = -prices[0]

        for i in range(1, len(prices)):

            if locMax + prices[i] < 0:
                locMax = -prices[i]
            else:
                res = max(locMax + prices[i], res)
        
        return res