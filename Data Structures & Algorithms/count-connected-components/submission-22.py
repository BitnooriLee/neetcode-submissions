class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #undirect
        dic = defaultdict(set)
        for s,e in edges:
            dic[s].add(e)
            dic[e].add(s)
        visited = set()
        cnt = 0
        def dfs(cur):
            nonlocal cnt 
            if cur in visited:
                return True
            visited.add(cur)
            for nxt in dic[cur]:
                if not dfs(nxt):
                    return False
            return True

        for i in range(n):
            if i not in visited:
                dfs(i)
                cnt+=1
                
        return cnt