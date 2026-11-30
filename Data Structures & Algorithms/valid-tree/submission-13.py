class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        seen = [0] * n 
        dic = defaultdict(set)
        for s,d in edges:
            dic[s].add(d)
            dic[d].add(s)
        output = 0
        def dfs(parent, cur):
            nonlocal output
            if seen[cur] == 2:
                return True
            if seen[cur] == 1:
                return False
            seen[cur] = 1
            for nxt in dic[cur]:
                if nxt == parent:
                    continue
                if not dfs(cur, nxt):
                    return False
            output+=1
            return True


        if not dfs(-1,0):
            return False
        return output == n
            
            
        