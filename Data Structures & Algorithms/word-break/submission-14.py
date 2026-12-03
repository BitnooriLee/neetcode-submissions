class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # DP i까지가 True인지
        DP = [False] * (len(s)+1) # i번째 글자까지 
        DP[0] = True
        wordset = set(wordDict)
        

        for i in range(len(s)+1):
            l = 1 
            while(i+l <= len(s)):
                if s[i:i+l] in wordset: 
                    if DP[i]: # DP[i-1]이 아니라 DP[i]를 봐야 함 
                        DP[i+l] = True
                l+=1
                
        return DP[len(s)]