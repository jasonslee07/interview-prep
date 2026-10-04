"""
Problem:
we are given a list of prereqs where it has lists of [a,b] means a is a prereq to b
we are also given some queries, where it has lists of [a,b] asking if a is a prereq to b
note that prereqs can be indirect so if a is a prereq to b and b is a prereq to c then a
is a prereq to c

Notes:
- first build the adjacency list
- then for each query, we can run bfs on the start (being the first number in the query) and see
  if we ever reach the target (being the second number in the query)

Time complexity: O(m*(V + E)) where m is size of queries and V is numCourses and E is size of prereqs
Auxiliary space: O(V + E) where V is numCourses and E is size of prereqs

"""

import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        

        al = [[] for _ in range(numCourses)]

        for i in range(len(prerequisites)):
            al[prerequisites[i][0]].append(prerequisites[i][1])

        def bfs(start: int, target: int):

            q = deque()
            q.append(start)
            v = set()
            v.add(start)

            while q:

                cur = q.popleft()
                if cur == target:
                    return True
                    
                for val in al[cur]:
                    if val not in v:
                        q.append(val)
                        v.add(val)
            
            return False
        
        res = []
        for query in queries:
            res.append(bfs(query[0],query[1]))
        
        return res