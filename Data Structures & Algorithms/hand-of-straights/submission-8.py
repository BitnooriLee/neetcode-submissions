class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        #완전 다른접근. 
        # 숫자 몇개인지. 숫자  ~ 숫자+ groupSize-1이 그 갯수만큼 다 있어야함 
        # 그룹이 2개가 아님!

        if len(hand)%groupSize != 0:
            return False
        
        cnt = Counter(hand)

        for num in sorted(cnt): # 순서대로 
            need = cnt[num]
            for j in range(num, num+groupSize):
                cnt[j] -= need #겹치는 경우 1 2 3    2 3 4 .. 
                if cnt[j] < 0:
                    return False
        return True