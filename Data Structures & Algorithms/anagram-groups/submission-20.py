class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #a-z cnt - key 
        # append dic O(n)
        # print values O(kn) Key 갯수 
        if len(strs) == 1:
            return [strs]
        output = []
        dic = defaultdict(list)
        
        for st in strs:
            #ky = Counter(st)
            #dic[tuple(ky)].append(st) 이러면 알파벳만 남고 키가 사라짐.
            counts = [0] * 26
            for ch in st:
                counts[ord(ch) - ord('a')] += 1
            dic[tuple(counts)].append(st)                

        for v in dic.values():
            output.append(v)

        return output