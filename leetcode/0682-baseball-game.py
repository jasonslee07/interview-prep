"""
Problem:
give list of operations
- "+" means append the sum of the previous two scores
- "D" means append the previous score * 2
- "C" means invalidate the previous score
then return the sum of all the scores
you can assume that all operations are valid

Notes:
- actually read the instructions

Time complexity: O(n) where n is the length of operations
Auxiliary space: O(n) where n is the length of operations
"""

from typing import List

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        record = []

        for op in operations:

            print(record)
            if op == "+":
                record.append(record[-1] + record[-2])
            elif op == "D":
                record.append(record[-1] * 2)
            elif op == "C":
                record.pop()
            else:
                record.append(int(op))
        
        res = 0
        for rec in record:
            res += rec
        return res