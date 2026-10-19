"""
Problem:
Given a list of nums where there is exactly one duplicate number (not as in one duplicate count of
this number but one number has duplicate(s))
find the duplicate number with constant extra space

Notes:
- treat nums like a linked list
- notice how there will be a cycle formed since there are duplicates 
- have a slow and fast pointer and once the slow and fast pointer meet in the cycle
  we move another pointer from the head and the slow pointer by one each iteration
  until they meet. that intersection is the duplicate number

Time complexity: O(n) where n is the size of nums
Auxiliary space: O(1)
"""

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        
        slow = nums[0]
        fast = nums[0]

        while True:

            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        cur = nums[0]

        while cur != slow:
            slow = nums[slow]
            cur = nums[cur]
        
        return cur