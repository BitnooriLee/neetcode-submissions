class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # 이미 포함된 그룹에서 가장 가까운 것부터 연결 heap
        # 그래프가 따로 없어서, 미리 다넣고 시작할 필요 없음 
        # heap에는 (맨하탄 거리, nxt)를 넣는다, 누적거리 x 간선만 
        # visited 는 방문했는지만 본다 

        n = len(points)
        visited = set()
        h = [(0,0)] # 0번 점에서 시작 
        total = 0 
        while len(visited) < n:
            cost,u = heapq.heappop(h)
            if u in visited:
                continue
            visited.add(u)
            total += cost
            for v in range(n):
                if v not in visited:
                    heapq.heappush(h, (abs(points[v][0] - points[u][0])+abs(points[v][1] - points[u][1]),v))
                
        return total



        