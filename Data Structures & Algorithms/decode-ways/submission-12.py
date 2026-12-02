class Solution:
    def numDecodings(self, s: str) -> int:
        #DP 는 모르겠으나 
        DP = [0] * (len(s)+1)
        DP[0] = 1
        for i in range(1,len(s)+1):
            if 0 < int(s[i-1]) <=9:
                DP[i] += DP[i-1]
            if i>=2 and 10<=int(s[i-2:i])<=26:
                DP[i] += DP[i-2]
        return DP[-1]
        