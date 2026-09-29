"""
Problem:
given a mounntain array, basically meaning there is a peak element where everything to the left
is in strictly increasing order and everything to the right is in strictly decreasing order
Return the index of the target
Return the index of target from left portion of mountain if found, otherwise right portion, otherwise -1

Notes:
- we can perform binary search to find binary search of the peak
    - if the element before mid is less than element at mid which is less than element after mid, then
      we know we are in the incrasing section and therefore have to search right
    - if the element before mid is greater than element at mid which is greater than element after mid, then
      we know we are in the decreasing section and therefore have to search left
- once we find the peak, we can then simply perform two binary searches, one on the increasing
  portion and one on the decreasing portion
- note that the mountainArr will always have at least 3 elements since you can't have a mountain with
  less than that. so therefore, we are guaranteed that the peak will not be the left or right in the beginning
  therefore we can set L=1 and R=length - 2, that way we don't have to worry about going out of bounds
  with m - 1 and m + 1

Time complexity: O(lgn) where n is the length of mountainArr
Auxiliary space: O(1)
"""

# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """

# edited this just so it wouldn't give error
class MountainArray:
   def get(self, index: int) -> int:
       return 0
   def length(self) -> int:
       return 0

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        length = mountainArr.length()

        # get the highest point

        l = 1
        r = length - 2
        peak = 0

        while l <= r:

            m = (l + r) // 2

            cur = mountainArr.get(m)
            before = mountainArr.get(m - 1)
            after = mountainArr.get(m + 1)

            # we are in the inc portion, so we have to explore right
            if before < cur < after:
                l = m + 1

            # we are in the dec portion, so we have to explore left
            elif before > cur > after:
                r = m - 1

            # we found peak
            else:
                peak = m
                break
        
        l = 0
        r = peak

        # we search the inc portion
        while l <= r:

            m = (l + r) // 2
            cur = mountainArr.get(m)

            if cur < target:
                l = m + 1
            elif cur > target:
                r = m - 1
            else:
                return m
        
        l = peak + 1
        r = length - 1

        while l <= r:

            m = (l + r) // 2
            cur = mountainArr.get(m)

            if cur < target:
                r = m - 1
            elif cur > target:
                l = m + 1
            else:
                return m
        
        return -1