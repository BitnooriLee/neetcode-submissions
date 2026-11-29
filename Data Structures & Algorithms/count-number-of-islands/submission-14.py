class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        m,n = len(grid),len(grid[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        visit = set()
        def bfs(x,y):
            q = deque()
            q.append((x,y))
            grid[x][y] = "0"
            while q:
                x,y = q.popleft()
                for dx,dy in move:
                    _x,_y =x+dx,y+dy
                    if 0<=_x <m and 0<=_y<n and grid[_x][_y]=="1":
                        q.append((_x,_y))
                        grid[_x][_y] = "0"

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res+=1
                    bfs(i,j)
        return res
        