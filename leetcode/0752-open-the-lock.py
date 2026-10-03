"""
Problem:
we are given a lock with 4 numbers that can each rotate between 0-9
we are also given deadends where we cannot rotate to that number
find the shortest amount of turns to get from 0000 to target

Notes:
- we can run bfs starting from 0000
- for each node, there are at most 8 edges (since 4 going up, and 4 going down)
- in python, doing -1 % 10 will be 9
- if we come across a deadend, we just won't go that way in the bfs

Time complexity: O(1) technically
Auxiliary space: O(1) technically
"""

import deque
class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        
        s = set(deadends)

        if "0000" in s:
            return -1
            
        v = set()
        q = deque()
        q.append("0000")
        level = 0

        while q:
            
            size = len(q)

            for _ in range(size):

                cur = q.popleft()
                
                if cur == target:
                    return level

                # check all 4 possibilities of going up

                for i in range(4):
                    num = str((int(cur[i]) + 1) % 10)
                    inc = cur[:i] + num + cur[i + 1:]

                    num = str((int(cur[i]) - 1) % 10)
                    dec = cur
                    dec = cur[:i] + num + cur[i + 1:]

                    if inc not in s and inc not in v:
                        q.append(inc)
                        v.add(inc)
                    if dec not in s and dec not in v:
                        q.append(dec)
                        v.add(dec)
            
            level += 1

        
        return -1