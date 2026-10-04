"""
Problem:
given time intervals, return true if none are overlapping
note that [4,5] and [5,6] are not considered overlapping

Notes:
- we can just sort the intervals
- and then we traverse intervals making sure the beginning of the current interval is greater
  or equal to the end of the prev interval

Time complexity: O(nlgn) where n is the size of intervals
Auxiliary space: O(n) where n is the size of intervals
"""

class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        
        intervals.sort()

        for i in range(1, len(intervals)):

            if intervals[i - 1][1] > intervals[i][0]:
                return False
        
        return True