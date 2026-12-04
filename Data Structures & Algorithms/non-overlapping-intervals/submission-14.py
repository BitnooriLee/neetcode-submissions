class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #intervals can be empty?
        #always s < e? 
        # s1 < s2? always? 
        if len(intervals) == 1:
            return 0 
        intervals.sort()
        cnt = 0

        s1,e1 = intervals[0]
        for s2,e2 in intervals[1:]:
            #nonOverlap, 새 구간으로 이동
            if e1 <= s2:
                e1 = e2 
                continue
            else:
                e1 = min(e1,e2) # e2가 더 큰 것을 제거, minimum number of intervals 이므로 
                cnt+=1

        
        return cnt 

        