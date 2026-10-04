"""
Problem:
we are given a list of equations where each equation is a list of [a,b] which represents a/b
values represents the values associated with each equation
so equations[i][0] / equations[i][1] = values[i]
and queries are lists of [a,b] where we want to determine what a/b is
answer all the queries and return that

Notes:
- notice that if we have a/b and b/c, then a/c is (a/b)(b/c)
- also notice that if we have a/b = 2, then b/a is 1/2
- we can represent the variables as nodes in a graph and the weight of the edges will be the values
  after doing the division
- since the variables are strings of letters or numbers, we convert it to intergers using a hashmap
- we will use an adjacency matrix as it's easier to store the weights in this
- when building the adjacency matrix, we will go through both a/b and b/a relationship
- for each query, we will just run bfs on the start
- in the queue for the bfs, we will need to store tuples of (val, res so far)

Time complexity: O(Q*V^2) where Q is size of queries and V is number of variables
Auxiliary space: O(V^2) where V is number of variables
"""

import deque
import List
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        

        variables = {}
        count = 0
        for eq in equations:

            if eq[0] not in variables:
                variables[eq[0]] = count
                count += 1
            if eq[1] not in variables:
                variables[eq[1]] = count
                count += 1

        # create adjacency matrix
        am = [[0 for _ in range(len(variables))] for _ in range(len(variables))]


        for i in range(len(equations)):
            am[variables[equations[i][0]]][variables[equations[i][1]]] = values[i]
            am[variables[equations[i][1]]][variables[equations[i][0]]] = 1/values[i]
        
        def bfs(start: int, end: int):
            
            q = deque()
            q.append((start, 1))
            v = set()
            v.add(start)

            while q:

                (cur, product) = q.popleft()
                if cur == end:
                    return product

                for i in range(len(am[cur])):

                    if am[cur][i] != 0 and i not in v:
                        q.append((i, product * am[cur][i]))
                        v.add(i)
            
            return -1
            
        
        res = []
        for query in queries:

            if query[0] not in variables or query[1] not in variables:
                res.append(-1)
            else:
                res.append(bfs(variables[query[0]], variables[query[1]]))

        return res