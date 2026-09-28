"""
Problem:
given a list of nums of n integers, where 1 <= element <= n - 1
there is only one repeated number, return this number

E.g. Input: nums = [1,3,4,2,2]
Output: 2

E.g. Input: nums = [3,3,3,3,3]
Output: 3

Notes:
- this problem is impossible
- visualize nums as a linked list where the index is connected to the element of that index

E.g. nums=[1,3,4,2,2]
then the LL would look like 0 -> 1 -> 3 -> 2 -> 4 -> 2 and then we have a cycle

- notice that if we perform a slow and fast pointer on this linked list, we will then reach a point
  in the cycle where slow == fast
- the distance of the slow pointer to the duplicate element is the same distance of the head to the duplicate
- therefore we initialize another pointer at the head, and then we move both pointers until they are the same
- this intersection is the duplicate number

- not intuitive at all

Time complexity: O(n) where n is the length of nums
Auxiliary space: O(1)
"""

import List
class Solution:
    
    def findDuplicate(self, nums: List[int]) -> int:

        slow = nums[0]
        fast = nums[0]

        while True:

            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow2 = nums[0]
        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]
        
        return slow