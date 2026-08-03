"""
Problem:
Given array of prices where each element is the price of the stock on that day
return the max profit you can make buying and selling stocks
You can buy and sell multiple stocks but you can't hold on more than one stock at a time
But you can sell and buy on the same day

Notes:
- not very intuitive but very simple solution
- just add up all the times we make a profit from day to day
- it is guaranteed that selling on every instance where the prev is lower will result
  in a profit greater than or equal to selling on a later instance

Time complexity: O(n) where n is the length of prices
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0

        for i in range(1, len(prices)):

            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        
        return profit