class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # always s < e? overlap exis in intervals? intervals can be empty? 
        #append, sort by start merge nlogn n 
        #check s,e ns,ne 
        # nonoverlap, overlap, rest 구간별로 나누기. while문 활용 
        

        if not intervals:
            return [newInterval]
        output = []
        i,l = 0, len(intervals)
        ns, ne = newInterval 
        while(i<l and intervals[i][1] < ns): #no overlap 
            output.append(intervals[i])
            i+=1
        while(i<l and  intervals[i][0] <= ne): #overlap 
            ns = min(intervals[i][0],ns)
            ne = max(intervals[i][1],ne)
            i+=1
        output.append([ns,ne]) # overlap끝나고나서 합쳐진 거 한번에 
        while(i<l):
            output.append(intervals[i])
            i+=1 

        return output
        