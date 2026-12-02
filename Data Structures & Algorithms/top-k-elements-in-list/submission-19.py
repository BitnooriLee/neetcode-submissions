class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnts = defaultdict(int)

        for n in nums:
            cnts[n]+=1
        h = []
        for ky,val in cnts.items():
            heapq.heappush(h, (val,ky))
            while len(h) > k:
                heapq.heappop(h)

        return [h[i][1] for i in range(k)]

            
        