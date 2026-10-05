"""
Problem:
given a list of intervals where some may be overlapping, return the min # of intervals we remove
so that none are overlapping
Note that [1,2] [2,3] is not considered overlapping

Notes:
- we can do a greedy approach
- we first sort the intervals by the start value
- we also keep track of the previous Interval
- for every iteration through intervals, we compare it with prevInterval. If the start of the current
  interval is less than the end of the prevInterval then that means they overlap. so we must remove either
  the previous interval or current interval.
  we can do a greedy approach and ALWAYS remove the interval with the larger end value

Time complexity: O(nlgn) where n is the size of intervals
Auxiliary space: O(n) where n is the size of intervals
"""

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        
        intervals.sort()
        res = 0
        prevInterval = intervals[0]

        for i in range(1, len(intervals)):

            if intervals[i][0] < prevInterval[1]:
                res += 1
                prevInterval[1] = min(prevInterval[1], intervals[i][1])
            else:
                prevInterval = intervals[i]
        
        return res