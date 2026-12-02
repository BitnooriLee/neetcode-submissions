class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0 
        def pal(l,r): # 몇번 늘어난지를 표시 
            cnt = 0
            while(l>=0 and r<len(s) and s[l] == s[r]):
                l-=1
                r+=1
                cnt += 1
            return cnt



        for i in range(len(s)):
            odd = pal(i,i)
            even = pal(i,i+1)
            
            res += (odd+even)

        return res 


        