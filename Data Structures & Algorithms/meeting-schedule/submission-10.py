"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

    #check if there's overlap
    #overlap empty? 
        #intervals.sort()
        if len(intervals) < 2:
            return True
        intervals.sort(key=lambda x:x.start)
        s1,e1 = intervals[0].start, intervals[0].end

        for interval in intervals[1:]:
            s2,e2 = interval.start, interval.end
            if e1 > s2:
                return False
            else:
                e1 = e2 
                s1 = s2

        return True 