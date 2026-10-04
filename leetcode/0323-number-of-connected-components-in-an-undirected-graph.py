"""
Problem:
given a list of edges where each edge is undirected, return how many components
there are in the graph formed by those edges

Notes:
- notice how this problem is similar to the Number of Islands problem
- convert edges to an adjacency list
- then for each node thats not already visited, we will run dfs (or could be bfs) on it
- everytime we run a new dfs, that means we found a new components

Time complexity: O(V + E) where V is n and E is the size of edges
Auxiliary space: O(V + E) where v is n and E is the size of edges
"""

class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        
        # build adjacency list
        al = [[] for _ in range(n)]

        for i in range(len(edges)):
            al[edges[i][0]].append(edges[i][1])
            al[edges[i][1]].append(edges[i][0])

        v = set()

        def dfs(cur: int):
            
            v.add(cur)

            for val in al[cur]:

                if val not in v:
                    dfs(val)
        
        components = 0
        for i in range(n):

            if i not in v:
                components += 1
                dfs(i)
        
        return components