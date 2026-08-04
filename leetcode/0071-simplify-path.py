"""
Problem:
Given a directory path, strip it down to its most simplified form
e.g. /Documents//Workspace/../Workspace -> /Documents/Workspace
Path always starts with "/", .. means backtrack, "/" between each directory, 
"." means current directory, more than one consecutive "/" just means single "/"
path doesn't end with "/"

Notes:
- use stack
- I found it easiest to use python's split in the beginning but I know 
  other people 
- string concatenation is expensive

Time Complexity: O(n) where n is length of path
Auxiliary space: O(n) where n is length of path
"""


class Solution:
  def simplifyPath(self, path: str) -> str:

    stck = []
    directories = path.split("/")

    for directory in directories:

      if directory == "" or directory == ".":
        continue
      if directory == "..":

        if not stck:
            continue
        stck.pop()
      else:
        stck.append(directory)
    
# this is a O(n^2) time complexity so shouldn't do this
    # for directory in stck:
    #   res += "/" + directory
    
    return "/" + "/".join(stck)