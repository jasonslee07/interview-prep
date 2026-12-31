"""
Problem:
given a absolute Unix style file path, simplify it
a single period '.' represents the current directory
'..' means to go back one directory
multiple "/" is treated as a single "/"
anything else is a directory/file name

the simplified path should start with "/" and should not end with "/"

e.g.
Input: path = "/home///user/Documents/../Pictures"
Output: "/home/user/Pictures"

Notes:
- we can use a stack to easily handle the ".."
- the stack will hold just the directories, not any slashes
- at the end, we will then join all the directories with "/" and also add a "/" to the beginnign
- when traversing through the path, we skip all "/"
- once we record an actual directory name, we see if it's ".."
    - if the stack is empty, we simply don't do anything
    - o.w. pop from stack
- we ignore directories that are empty string or "."

Time complexity: O(n) where n is the length of path
Auxiliary space: O(n) where n is the length of path
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        
        stck = []


        i = 0

        while i < len(path):

            while i < len(path) and path[i] == "/":
                i += 1
            
            start = i
            while i < len(path) and path[i] != "/":
                i += 1
            
            toAdd = path[start:i]
            if toAdd == "..":
                if stck:
                    stck.pop()
                
            elif toAdd != "" and toAdd != ".":
                stck.append(toAdd)
        
        return "/" + "/".join(stck)