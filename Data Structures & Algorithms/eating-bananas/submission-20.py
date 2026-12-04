class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #xxxxooooo min k 
       
        # pile in piles / k -> time 
        #sum of time<= h 
        #len(piles) < h ? 
        # totalTime 
        # 1<= k <= max(piles) 
        def tot(speed):
            t = 0 
            for pile in piles:
                t += math.ceil(pile/speed)
            return t <= h
            
        l, r = 1, max(piles)
        res = r
        while(l<=r):
            m = (r-l)//2 + l 
            if tot(m):
                res = m 
                r = m -1 
            else:
                l = m + 1
        return res



