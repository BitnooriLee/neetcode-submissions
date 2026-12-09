class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
    #더 간단한 풀이 
    # a b c 쌍중에 셋중 어느것도 넘기지 않고, 그중에 target a b c 랑 같은게 있는지 체크 
        if len(triplets) == 1:
            return triplets[0] == target

        cnt = set() # 중복 숫자가 나올 수 있으므로 
        x,y,z = target
        for a,b,c in triplets:
            if a > x or b > y or c >z:
                continue
            if a == x:
                cnt.add(1)
            if b == y:
                cnt.add(2)
            if c == z:
                cnt.add(3)
        return len(cnt) == 3
