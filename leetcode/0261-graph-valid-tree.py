"""
Problem:
given a list of edges where [a,b] means a is connected to b (undirected) return true
if the formed graph is a tree and false otherwise

Notes:
- a tree is a connected graph with NO CYCLES
- so we can convert edges into an adjacency list, and then perform dfs on it
- if we ever come across a node thats already in our visited set and that is NOT
  a parent of the current node, then we know there is a cycle
- note that we can't do the same strategy in course scheduler for detecting cycles of using 
  a set for the current path since in that problem, the graph was directed but here the graph
  is undirected
- at the end, we also have to check that the graph was connected, so an easy way to do that
  is to see if the size of visited equals n

Time complexity: O(E + V) where E is size of edges and V is n
Auxiliary space: O(E + V) where E is size of edges and V is n
"""

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        
        al = [[] for _ in range(n)]

        for edge in edges:
            al[edge[0]].append(edge[1])
            al[edge[1]].append(edge[0])

        v = set()
        tree = True
        
        def dfs(cur: int, parent: int):
            
            nonlocal tree
            v.add(cur)

            for val in al[cur]:
                
                if val in v and val != parent:
                    tree = False
                if val not in v:
                    dfs(val, cur)
        
        dfs(0, -1)

        if len(v) != len(al):
            tree = False
        return tree