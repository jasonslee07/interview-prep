"""
Problem:
given a connected undirected graph, make a deep copy of it

Notes:
- we need to have a hashmap that stores the old nodes to new nodes
  because when creating neighbors for the copy, if we come across a neighbor
  that has already been explored before, then we add the hashmap value to the neighbors, not 
  a new value

Time complexity: O(V + E) where V is the # of nodes and E is # of edges
Auxiliary space: O(V + E) where V is # of nodes and E is # of edges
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
            
        v = {}
    
        def dfs(node, newNode):
            
            v[node] = newNode

            newNode.val = node.val
            newNode.neighbors = []
            
            for i in range(len(node.neighbors)):

                if node.neighbors[i] not in v:
                    newNode.neighbors.append(Node())
                    dfs(node.neighbors[i], newNode.neighbors[i]) 
                else:
                    newNode.neighbors.append(v[node.neighbors[i]])

        start = Node()
        dfs(node, start)
        return start