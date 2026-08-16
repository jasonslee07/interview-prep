"""
Problem:
given an array, return all elements that appear more than n // 3 times

Notes:
- the res will never be more than 2 elements
- the easy solution would be to use a hashmap, count the occurences, and then its easy to determine
  which elements are more than n // 3 
	- but although this solution is linear time, it's also linear extra space
- a linear time and constant extra space solution is to use a hashmap, but the number of elements in
  it will never exceed 2
- we go through the array, and count the occurence of each element in the hashmap, but when we add a 
  third element to the hashmap, we decrement all the occurences by 1 and delete all keys that have a value
  of zero
- in the end, the hashmap will contain elements that MAY be correct, so we have to verify each one (will be at most 2 verifications)

Time complexity; O(n)
Auxiliary space: O(1)
"""

from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        count = {}

        for num in nums:

            count[num] = count.get(num, 0) + 1

            if len(count) == 3:

                temp = {}

                for key in count:
                    count[key] -= 1
                    
                    if count[key] > 0:
                        temp[key] = count[key]
                count = temp

        res = []

        for key in count:
            
            freq = 0

            for num in nums:
                if num == key:
                    freq += 1
            if freq > (len(nums) // 3):
                res.append(key)
        return res