"""
Problem:
given some non overlapping intervals in sorted order, insert newInterval into there
if that new interval overlaps with some intervals, then merge them
E.g. Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]

Notes:
- for each interval, we can have 3 cases
    1. one is that the end of the newInterval is less than the beginning of the current interval
       in this case we can just append newinterval and then append the rest of intervals and return that
    2. one is that the beginning of newInterval is greater than the end of the current interval
       in this case we just add the current interval
    3. if neither of these is true, then we have an overlapping interval (could be anything overlapping)
       so the start of the new interval is now the min of the beginning of the cur interval and new interval
       and the end is the max of the end of the cur interval and new interval
- remember that at the end, we have to add our interval (since that meant the first if statement never ran)

Time complexity: O(n) where n is the size of intervals
Auxiliary space: O(1)
"""

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        
        res = []

        for i in range(len(intervals)):

            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                res += intervals[i:]
                return res
            
            if newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else:
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])
        res.append(newInterval)
        return res