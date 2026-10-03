"""
Problem:
we are given a list of prerequisites where each is a list in the format of [a,b]
where this means that b is a prerequisite to a
Find out if we can take all the courses

Notes:
- we can build an adjacency list and then run dfs on this
- notice that we cannot finish all courses if there is a cycle in the graph
- we will have a set which represents the nodes in our current path
- if we come across a node that's in that set, we know there is a cycle
- remember that we have to remove the node from the curPath set after we visit all the neighbors

Time complexity: O(V + E) where V is numCourses and E is the size of prerequisites
Auxiliary space: O(V + E) where V is numCourses and E is the size of prerequisites
"""


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        
        # detect if there's a cycle in the graph

        al = [[] for _ in range(numCourses)]

        for i in range(len(prerequisites)):
            al[prerequisites[i][1]].append(prerequisites[i][0])

        v = set()
        curPath = set()

        cycle = False

        def dfs(cur: int):

            nonlocal cycle
            v.add(cur)
            curPath.add(cur)

            for val in al[cur]:
                
                if val in curPath:
                    cycle = True
                
                if val not in v:
                    dfs(val)
            
            curPath.remove(cur)

        for i in range(numCourses):
            dfs(i)

        if cycle:
            return False
        return True