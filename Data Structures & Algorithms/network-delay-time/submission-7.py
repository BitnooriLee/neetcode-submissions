class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #dic source : destination, 
        
        # 1->4, +4 vs 3->4 +1 어떻게 비교?
        # heap 거리, 도착점 
        # visited[노드]: 거리 
        # dic, 노드: 다음노드,거리 
        visited = {}
        dic = defaultdict(list)
        for s,e,d in times:
            dic[s].append((e,d))
        h = [(0,k)]

        while h:
            dis, end = heapq.heappop(h)
            if end in visited:
                continue
            visited[end] = dis
            for nxt, _dis in dic[end]:
                if nxt not in visited:
                    heapq.heappush(h,(dis+_dis,nxt))


        return max(visited.values()) if len(visited) == n else -1
            

        

        