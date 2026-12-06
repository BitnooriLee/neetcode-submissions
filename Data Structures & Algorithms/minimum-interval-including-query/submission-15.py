class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        _queries = sorted([(q,i) for i,q in enumerate(queries)])
        res = [-1] * len(queries)
        h = []
        j = 0 
        for q,i in _queries:
            while j < len(intervals) and q >= intervals[j][0]: #start <= q
                s,e = intervals[j]
                heapq.heappush(h, (e-s+1,e))
                j+=1
            while h and h[0][1] < q: # end < q 
                heapq.heappop(h)

            if h:
                res[i] = h[0][0]

        return res  
        