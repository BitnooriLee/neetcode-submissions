class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0 
        move = [(0,1),(1,0),(0,-1),(-1,0)]
        m,n = len(grid),len(grid[0])

        def bfs(i,j):
            q = deque()
            grid[i][j] = 0 
            q.append((i,j))
            tmp = 1 
            while q:
                x,y = q.popleft()
                for dx,dy in move:
                    _x,_y = x+dx, y+dy
                    if 0<=_x<m and 0<=_y<n and grid[_x][_y]==1:
                        grid[_x][_y] = 0
                        q.append((_x,_y))
                        tmp+=1
            return tmp
                    

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    tmp = bfs(i,j)
                    res = max(res,tmp)

        return res 








        