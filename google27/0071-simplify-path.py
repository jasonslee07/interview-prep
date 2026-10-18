"""
Problem:
we are given a VALID unix path, and we want to return the simplified form of it
- "." means current dir
- ".." means go back one dir

E.g. Input: path = "/home//foo/program/../leetcode"
Output: "/home/foo/leetcode"

Notes:
- we can use a stack
- at the end, we join all the directories together with a "/" and also add a "/" in the beginning
- we go through path, and once we reach a "/" we keep going until we dont have "/", this means
  we're now at the start of the directory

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

            j = i
            while i < len(path) and path[i] != "/":
                i += 1

            content = path[j:i]

            if content == "..":

                if stck:
                    stck.pop()
            elif content == "." or content == "":
                continue
            else:
                stck.append(content)

        return "/" + "/".join(stck)