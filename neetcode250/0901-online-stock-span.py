"""
Problem:
we are given a stream of stock prices
the span is considered the # of previous consecutive elements (inclusive of the current stock)
that are less than or equal to the current price
e.g. sps we have [7,2,1,2] and then we add 2. the span is 4

Notes:
- for every new price, we have to search backwards through our array to find out how many
  elements are less than price
    - but notice how we can use our previous work to help us
    - sps we have x in self.span and we're adding y
      if x < y, then that also means all the prices in x's span are also less than y
    - so we can make jumps of spans, rather than going one by one

Time complexity: O(n) where n is the # of calls performed to next
Auxiliary space: O(n) where n is the # of calls performed to next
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