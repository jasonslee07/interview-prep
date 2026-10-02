"""
Problem:
given a string of digits, we want all the possible combinations those digits can be when converted
to its associated letters
see the hashmap below for the associated letters

Notes:
- we can view this problem as a decision tree
- at each digit, we have 3 decisions (or 4 for 7 and 9)
    - we will recurse on each of those 3/4 decisions and then undo our result afterwards
- base case is when i hits end of digits, in which case we append our combination
- use a hashmap to make life easier

Time complexity: O(n*4^n) where n is the length of digits
Auxiliary space: O(n) where n is the length of digits
"""

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        

        m = {}
        m["2"] = ["a","b","c"]
        m["3"] = ["d","e","f"]
        m["4"] = ["g","h","i"]
        m["5"] = ["j","k","l"]
        m["6"] = ["m","n","o"]
        m["7"] = ["p","q","r","s"]
        m["8"] = ["t","u","v"]
        m["9"] = ["w","x","y","z"]

        res = []
        cur = []
        def backtrack(i):

            if i == len(digits):
                res.append("".join(cur.copy()))
                return

            # three decisions
            
            cur.append(m[digits[i]][0])
            backtrack(i + 1)
            cur.pop()

            cur.append(m[digits[i]][1])
            backtrack(i + 1)
            cur.pop()

            cur.append(m[digits[i]][2])
            backtrack(i + 1)
            cur.pop()

            if digits[i] == "7" or digits[i] == "9":

                cur.append(m[digits[i]][3])
                backtrack(i + 1)
                cur.pop()
            
        backtrack(0)
        return res