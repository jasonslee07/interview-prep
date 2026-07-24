"""
Problem:
It's lile calculating Fibonacci sequence but instead of sum of previous 2, it's sum
of previous 3. 
Base cases:
T0 = 0, T1 = 1, T2 = 1
Recursive cases: T3 = T0 + T1 + T2 = 2, etc

Notes:
- make sure to set DP array to n + 1 since we're starting at T0 (could also start
  at T1 since T0 is just 0)
- Don't forget base cases in the beginning for the first three

Time complexity: O(n) where n is the input n
Auxiliary space: O(n) where n is the input n
"""

class Solution:
    def tribonacci(self, n: int) -> int:
        
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1

        trib = [0] * (n + 1)
        trib[1] = 1
        trib[2] = 1


        for i in range(3, n + 1):
            trib[i] = trib[i - 1] + trib[i - 2] + trib[i - 3]
        
        return trib[-1]
