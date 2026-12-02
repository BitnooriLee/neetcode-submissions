from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m,n = len(grid), len(grid[0])
        #q(2,2) t=0 -> 1 if fresh, ... fresh = 0 
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        fresh = 0 
        q = deque()
        t = 0
        visited = set()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh+=1 
 
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
        #rotten인데, time을 언제 업데이트 하지? 
        while q and fresh > 0: #핵심 
            t += 1
            for _ in range(len(q)): #핵심 
                x,y = q.popleft()
                
                for dx,dy in move:
                    _x,_y = x+dx,y+dy
                    if 0<=_x<m and 0<=_y<n and grid[_x][_y] == 1 and (_x,_y) not in visited: #find fresh 
                        fresh -=1
                        grid[_x][_y] = 2
                        q.append((_x,_y))
                        visited.add((_x,_y))

        return t if fresh == 0 else -1 

