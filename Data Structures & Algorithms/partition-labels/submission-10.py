class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #연속되게 partition
        # a ...a 까지, 이 사이에 있는것까지 다 포함해야함. 
        # dic[key] = max index
        dic = defaultdict(int)
        for i in range(len(s)):
            dic[s[i]] = i 
        
        output = []
        start = 0 
        while(start<len(s)):
            end = dic[s[start]]
            i = start
            while(i<=end):
                end = max(end,dic[s[i]])
                i +=1
            output.append(end-start+1)
            start = end+1
        return output
        