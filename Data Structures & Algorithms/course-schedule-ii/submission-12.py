class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dic = defaultdict(set)
        output = []
        for crs, pre in prerequisites:
            dic[crs].add(pre)
        visit = [0] * numCourses

        def dfs(i):
            if visit[i] == 2:
                return True
            if visit[i] == 1:
                return False
            visit[i] = 1
            for nxt in dic[i]:
                if not dfs(nxt):
                    return False
            visit[i] = 2
            output.append(i)
            return True
                

        for n in range(numCourses):
            if not dfs(n):
                return []
        
        return output
