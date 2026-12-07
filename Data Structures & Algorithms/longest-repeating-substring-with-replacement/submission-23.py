class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #그냥 다른것만 표시하면 최대와 다른게 X인지 Y인지 모름 
        dic = defaultdict(int) # 현재 windows안에 걸 count
        res = 0
        start = 0 
        max_f = 0 
        for end in range(len(s)):
            dic[s[end]] += 1
            max_f = max(max_f, dic[s[end]])
            if end-start+1 - max_f > k:
                dic[s[start]]-=1
                start += 1
            res = max(res, end-start+1)
        return res 