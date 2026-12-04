class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # intervals empty?, always s<=e ? 
        # s1 e1 s2 e2 
        intervals.sort() 
        if len(intervals) == 1:
            return intervals
        output = []
        s1,e1 = intervals[0]

        for i in range(1,len(intervals)):
            s2,e2 = intervals[i]
            # no overlap
            if e1 < s2:
                output.append([s1,e1])
                s1,e1 = s2,e2
            else:
                s1 = min(s1,s2)
                e1 = max(e1,e2)
        output.append([s1,e1])
            
        return output