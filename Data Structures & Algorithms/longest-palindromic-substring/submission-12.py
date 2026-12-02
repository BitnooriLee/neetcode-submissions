class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        # expand
        def expand(l,r):
            while(l>=0 and r<len(s) and s[l] == s[r]):
                    l-=1
                    r+=1
            return s[l+1:r] # 더 가면 안되는 자리에서 멈춰서 바깥을 자르고, 그럼 짝수일때도 "" 이게됨 

        for i in range(len(s)):
            odd = expand(i,i)
            even = expand(i,i+1)
            
            if len(odd)>len(res):
                res = odd
            if len(even)>len(res):
                res = even
            
        return res


            







        