"""
Problem:
given times of meetings, determine the min # of meeting rooms needed
Note that [1,2] and [2,1] is NOT considered overlapping

Notes:
- what the question is really asking is what is the max # of meetings happening at the same time
- we store the start times and end times, sort them, and then we do a 2 pointer approach
  where we increment i and increase our room count whenever the current start time is less than
  the current end time
  vice versa for other way
- this problem makes no sense. i have google interview tmw, plz manifesting good luck

Time complexity: O(nlgn) where n is the size of intervals
Auxiliary space: O(n) where n is the size of intervals
"""

class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        
        start = []
        end = []

        for interval in intervals:
            start.append(interval[0])
            end.append(interval[1])

        start.sort()
        end.sort()
        count = 0
        res = 0

        i = 0
        j = 0

        while i < len(start):

            if start[i] < end[j]:
                count += 1
                res = max(res, count)
                i += 1
            else:
                j += 1
                count -= 1
        
        return res