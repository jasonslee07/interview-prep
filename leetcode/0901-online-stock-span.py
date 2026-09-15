"""
Problem:
design a class that collects prices and determines the span of each price
the span is defined as the number of consecutive elements (including the added one) that are
less than or equal to the one being added
e.g. if we already had prices = [7,2,1,2], and then we added 2,
     the span of that 2 would be 4, because it's [2,1,2,2]

e.g. 
here's what the span would be if we add 7,2,1,2,2
prices=[7,2,1,2,2]
span=[1,1,1,3,4]

Notes:
- we have 2 stacks, one for prices and one for spans
- when we add a price, we see if it's greater or equal to the top of the prices stack
  as this would be the most recent one
- bro screw this problem, it acc makes no sense

Time complexity: O(n)
Auxiliary space: O(n)
"""

class StockSpanner:

    def __init__(self):

        self.prices = [0]
        self.span = [0]

    def next(self, price: int) -> int:

        i = len(self.prices) - 1
        cur = self.prices[i]

        while self.span and cur <= price:

            i -= self.span.pop()
            cur = self.prices[i]

        self.span.append(len(self.prices) - i)
        self.prices.append(price)
        return self.span[-1]
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price) 