"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

# stack으로하면 직전꺼만 알수있고, 늦게시작해도 더 빨리 끝나는게 있네. minheap? 
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) <= 2:
            return len(intervals)
        output = 1 
        
        intervals.sort(key=lambda x:x.start)
        s1,e1 = intervals[0].start, intervals[0].end
        h = [(e1,s1)]
        for interval in intervals[1:]:
            s2,e2 = interval.start, interval.end
            while h and h[0][0] <= s2:
                heapq.heappop(h)
            heapq.heappush(h, (e2,s2))
            output = max(output, len(h))
            s1,e1 = s2,e2 

        
        return output