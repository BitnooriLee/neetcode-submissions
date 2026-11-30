class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #fresh orange BFS, shortest rotten, max of dis_of_shortest

        m,n = len(grid), len(grid[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        fresh = 0 
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1 
        res = 0 
        def bfs():
            nonlocal fresh, res
            while fresh>0 and q:
                res +=1
                l = len(q)
                for _ in range(l):
                    x,y = q.popleft()
                    for dx,dy in move:
                        _x,_y = x+dx, y+dy
                        if 0<=_x<m and 0<=_y<n and grid[_x][_y] == 1:
                            fresh -= 1
                            grid[_x][_y] = 2
                            q.append((_x,_y))
                
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j))
        bfs()
        
        return res if not fresh else -1