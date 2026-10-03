"""
Problem:
we are given a list of prerequisites where each is a list in the format of [a,b]
where this means that b is a prerequisite to a
Find the order to take the courses in order to finish all courses

Notes:
- we can run dfs on each course
- keep a path set to determine if there are cycles, if there's cycles then return []
- note that since I represented the graph as prerequisite -> course, instead of
  course -> prerequisite, we have to reverse the order at the end

Time complexity: O(E + V) where E is size of prereqs and V is numCourses
Auxiliary space: O(E + V) where E is size of prereqs and V is numCourses
"""

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        # build the adjacency list
        al = [[] for _ in range(numCourses)]

        for i in range(len(prerequisites)):
            al[prerequisites[i][1]].append(prerequisites[i][0])

        v = set()
        path = set()
        order = []
        cycle = False

        def dfs(cur: int):
            nonlocal cycle
            v.add(cur)
            path.add(cur)
            
            for val in al[cur]:
                
                # cycle found
                if val in path:
                    cycle = True
                if val not in v and val not in path:
                    dfs(val)

            path.remove(cur)
            order.append(cur)
        
        for i in range(numCourses):

            if i not in v:
                dfs(i)
                if cycle:
                    return []
        order.reverse()
        return order
