class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1이 연속으로 있어야? 
        # s1의 각 ch이 같은 갯수로 있으면 됨, 순서상관x 
        # start 는 windows가 s1 길이보다 커질때만 늘린다 
        
        cnt_s1 = [0] * 26
        cnt_s2 = [0] * 26 
        for ch in s1:
            cnt_s1[ord(ch)-ord('a')] += 1 
        match = 26 - len(set(s1))
        start = 0
        for end in range(len(s2)):
            ce = ord(s2[end])-ord('a')
            cnt_s2[ce] +=1
            if cnt_s2[ce] == cnt_s1[ce]:
                match+=1
            elif cnt_s2[ce] == cnt_s1[ce]+1:
                match -=1
            if end >= len(s1):
                cs = ord(s2[start])-ord('a')
                cnt_s2[cs]-=1
                if cnt_s2[cs] == cnt_s1[cs]:
                    match+=1
                elif cnt_s2[cs]+1 == cnt_s1[cs]:
                    match -=1
                start+=1
            if match == 26:
                return True
        return False
        

            
        