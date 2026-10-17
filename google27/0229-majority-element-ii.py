"""
Problem:
given a list of nums, return all nums that appear more than floor(n / 3) times

Note:
- there can never be more than 2 elements in the answer
- we can use a hashmap that will always have at most 2 elements (well i guess its 3..) in it
- we just keep the count of the elements in the hashmap
- but when the size gets to 3, we decrement everything and delete all elements with
  a count of 0
- at the end, we need to check if the counts of (at most 2) elements are greater
  than floor(n / 3)

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        m = {}

        for num in nums:

            m[num] = m.get(num, 0) + 1

            if len(m) == 3:

                new_m = {}

                for key in m:
                    m[key] -= 1

                    if m[key] > 0:
                        new_m[key] = m[key]
                m = new_m
        
        res = []

        for key in m:

            if nums.count(key) > len(nums) // 3:
                res.append(key)
        return res