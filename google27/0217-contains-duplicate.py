"""
Problem:
determine if nums contains any duplicate numbers

Notes:
- we will have a hashset that will store all the processed elements so far
- this will allow us to lookup an element in constant time to see if we've already seen it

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