"""
Problem:
there are some stock prices and next(price) will add that stock price to the sequence
next will also return the span which is defined as the number of consecutive prices
that were lower than that price
E.g. [7,2,1,2] and the price of the stock today is 2, then the span of today is 4

Notes:
- just store in array where each element is a tuple of the (price, span)
- then when we're adding a price and searching for how long the span is, we can make
  jumps of "span" from the prev elements

Time complexity: O(1) amortized
Auxiliary space: O(n)
"""

class StockSpanner:

    def __init__(self):
        self.span = []

    def next(self, price: int) -> int:

        i = len(self.span) - 1

        while i >= 0 and self.span[i][0] <= price:
            i -= self.span[i][1]
        
        self.span.append((price, len(self.span) - i))
        return self.span[-1][1]

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)