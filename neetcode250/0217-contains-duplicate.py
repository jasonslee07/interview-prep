"""
Problem:
determine if there are duplicates in nums

Notes:
- we will have a hashset since it allows constant lookup time
- we go through nums and at each element we check if it's in our hashset
- if it is then there's duplicates, o.w. we add to hashset

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(n) where n is the size of nums
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        s = set()

        for num in nums:

            if num in s:
                return True
            s.add(num)
        return False