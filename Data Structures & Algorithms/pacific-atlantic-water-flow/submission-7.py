class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m,n = len(heights), len(heights[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        output = []
        v_p = set()
        v_a = set()
        def dfs (x,y, visited):
            for dx,dy in move:
                _x,_y = x+dx, y+dy
                if 0<=_x<m and 0<=_y<n and heights[_x][_y] >= heights[x][y] and (_x,_y) not in visited:
                    visited.add((_x,_y))
                    dfs(_x,_y,visited)
        

        #Pacific 
        for i in range(m):
            v_p.add((i,n-1))
            dfs(i,n-1,v_p)
        for j in range(n):
            v_p.add((m-1,j))
            dfs(m-1,j,v_p)
        #Atlantic
        for i in range(m):
            v_a.add((i,0))
            dfs(i,0,v_a)
        for j in range(n):
            v_a.add((0,j))
            dfs(0,j,v_a)
        for i in v_p:
            if i in v_a:
                output.append(i)
        return output