"""
Problem:
given some intervals, merge the overlapping ones
note that for e.g. [1,4] [4,5] are overlapping because of the 4
E.g. Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].

Notes:
- we should first sort intervals by the starting element
- then we can traverse through intervals
- we will keep track of a current interval (similar to the problem "Insert Interval")
- if the end of that current interval is less than the beginning of intervals[i] then that means
  we can just add current interval to our res and set curInterval to intervals[i]
- if not that case, then we must have overlapping intervals
    - note that you might be thinking, what about the case where the beginning of curInterval
      is greater than intervals[i], well this will NEVER happen because intervals is sorted and we're
      traversing in ascending order
- so if we have overlapping intervals, then change the beginning of curInterval to be the min of both beginnings
  of curInterval and intervals[i]. And also change the end of curInterval to be the max of both ends of
  curInterval and intervals[i]
- its useful to draw a picture

Time complexity: O(nlgn) where n is the size of intervals
Auxiliary space: O(n) where n is the size of intervals
"""

import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort()
        res = []
        curInterval = intervals[0]

        for i in range(1, len(intervals)):

            if curInterval[1] < intervals[i][0]:
                res.append(curInterval)
                curInterval = intervals[i]
            else:
                curInterval[0] = min(curInterval[0], intervals[i][0])
                curInterval[1] = max(curInterval[1], intervals[i][1])
        
        res.append(curInterval)
        
        return res