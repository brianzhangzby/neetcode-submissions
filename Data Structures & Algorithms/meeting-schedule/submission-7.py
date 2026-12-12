"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 1 or len(intervals) == 0:
            return True
        intervals = sorted(intervals, key=lambda x: x.end)
        

        for interval in intervals:
            print(interval.start, interval.end)
        end = intervals[0].end
        for i in range(1, len(intervals)):
            if intervals[i].start < end:
                return False
            end = intervals[i].end
        return True