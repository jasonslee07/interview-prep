"""
Problem:
we are given a lock

"""

import deque
class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        
        # each node has 8 neighbors

        v = set()
        for d in deadends:
            v.add((int(d[0]), int(d[1]), int(d[2]), int(d[3])))
        
        if (0,0,0,0) in v:
            return -1
            
        q = deque()
        q.append((0,0,0,0))
        v.add((0,0,0,0))
        disp = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[0,0,0,-1]]

        t = (int(target[0]), int(target[1]), int(target[2]), int(target[3]))
        frontier = 0

        while q:
            
            size = len(q)

            for _ in range(size):

                (first, second, third, fourth) = q.popleft()

                if (first, second, third, fourth) == t:
                    return frontier

                # check all 8 neighbors
                for d in disp:
                    one = (first + d[0]) % 10
                    two = (second + d[1]) % 10
                    three = (third + d[2]) % 10
                    four = (fourth + d[3]) % 10

                    if (one, two, three, four) not in v:
                        q.append((one, two, three, four))
                        v.add((one, two, three, four))
            
            frontier += 1

        return -1