class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #0에서 숫자로 채우기. 숫자가 -1이나 INF가 아니면 먼저들어감 
        #근데 다른 0에서 더 가까운 경우? min으로 업뎃? -> 필요없이 0을 모두 q에 넣고 시작 
        #nearest treasure 니까 bfs?
        #-1 travelx, INF travel o 
        INF = 2147483647
        m,n = len(grid), len(grid[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        q = deque()
        def bfs(i,j):            
            while q:
                x,y = q.popleft()
                for dx,dy in move:
                    _x,_y = x+dx, y+dy
                    if 0>_x or m<=_x or 0>_y or n<=_y or grid[_x][_y] == -1:
                        continue 
                    if grid[_x][_y] == INF:
                        q.append((_x,_y)) 
                        grid[_x][_y] = grid[x][y] +1 


        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i,j))
        bfs(i,j)
        