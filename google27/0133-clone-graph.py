"""
Problem:
given the source of a graph, make a deep copy of the graph and return the new source

Notes:
- just perform DFS over the graph
- when checking the neighbors in DFS, we check whether the neighbor is already in the hashmap
  if it is then we still need to make the connection by adding the neighbor so we can just take
  the associated node from the hashmap and add it to the newNode neighbors
  but if the neighbor is not in hashmap, then we need to create a new node

Time complexity: O(E + V) where V is the # of vertices and E is the # of edges
Auxiliary space: O(V) where V is the # of vertices and E is the # of edges
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return None
        m = {}
        def dfs(cur, newCur):

            m[cur] = newCur

            for neighbor in cur.neighbors:
                
                if neighbor not in m:
                    newNode = Node(neighbor.val)
                    newCur.neighbors.append(newNode)
                    dfs(neighbor, newNode)
                else:
                    newCur.neighbors.append(m[neighbor])

        source = Node(node.val)
        dfs(node, source)

        return source