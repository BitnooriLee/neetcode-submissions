class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # DP i까지가 True인지
        DP = [False] * (len(s)+1)
        DP[0] = True
        wordset = set(wordDict)
        

        for i in range(len(s)+1):
            l = 1 
            while(i+l <= len(s)):
                if s[i:i+l] in wordset:
                    if DP[i]:
                        DP[i+l] = True
                l+=1
                
        return DP[len(s)]