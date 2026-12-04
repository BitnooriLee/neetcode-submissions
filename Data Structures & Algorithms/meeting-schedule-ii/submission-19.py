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
        output = 0
        
        intervals.sort(key=lambda x:x.start)
        h = []
        for interval in intervals:
            s,e = interval.start, interval.end
            while h and h[0][0] <= s:
                heapq.heappop(h)
            heapq.heappush(h, (e,s))
            output = max(output, len(h))
           

        
        return output