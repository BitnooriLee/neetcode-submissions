class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        m,n = len(grid),len(grid[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        visit = set()
        def dfs(x,y):
            for dx,dy in move:
                _x,_y =x+dx,y+dy
                if 0<=_x <m and 0<=_y<n and (_x,_y) not in visit and grid[_x][_y]=="1":
                    visit.add((_x,_y))
                    dfs(_x,_y)
                    


        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i,j) not in visit:
                    visit.add((i,j))
                    res+=1
                    dfs(i,j)
                    


        return res
        