class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dic = defaultdict(set) #list?
        for cur, pre in prerequisites:
            dic[pre].add(cur)
        visit = [0] * numCourses
        def dfs(cur):
            if visit[cur] == 2:
                return True
            if visit[cur] == 1:
                return False
            for nxt in dic[cur]: 
                visit[cur] = 1
                if not dfs(nxt):
                    return False
                visit[cur] = 2
            return True

        for cur in range(numCourses):
            if not dfs(cur):
                return False

        return True

        