class Solution:
    #아이디어 length # strings 
    # #length strings면 string앞에 숫자인경우 어디까지인지 모름
    # 근데 #이게 256 아스키에 포함 안되나? 
    def encode(self, strs: List[str]) -> str:
        res = []
        for st in strs:
            res.append(str(len(st)))
            res.append("#")
            res.append(st)

        return ("".join(res))

    def decode(self, s: str) -> List[str]:
        res = []
        start = 0
        while(start<len(s)):
            cur = start
            while s[cur]!= "#":
                cur+=1 
            length = int(s[start:cur])
            res.append(s[cur+1:cur+length+1])
            start = cur+length+1
        return res
                
                



