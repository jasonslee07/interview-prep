"""
Problem:
given a list of nums, return all elements that appear greater than floor(n/3) times

Notes:
- the trivial way to do this is to just count the freq of each element
- but what if we want to use only constant extra space
- notice how the result will never have more than 2 elements
- we can have a hashmap that will never hold more than 2 elements (ig its 3 in reality)
- go through nums, and at each iteration, we increment the count of the current element
  if we end up with len(3) for the hashmap then we decrement everything by 1
  all counts of 0, we will then delete
    - notice how in python we cant delete from the hashmap while iterating over it
      so we can instead have a list of keys to delete and then delete it after we do
      our iteration
- at the end, the elements left in our hashmap are NOT GUARANTEED to be correct so we have to make sure
  they are greater than floor(n/3), but again we only have to do this at most 2 times

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        m = {}

        for num in nums:

            m[num] = m.get(num, 0) + 1

            # we need to decrement everything
            if len(m) == 3:
                
                toDel = []
                for key in m:
                    m[key] -= 1

                    if m[key] == 0:
                        toDel.append(key)
                
                for key in toDel:
                    del m[key]

        res = []

        for key in m:

            count = 0

            for num in nums:
                if num == key:
                    count += 1

            if count > len(nums) // 3:
                res.append(key)

        return res