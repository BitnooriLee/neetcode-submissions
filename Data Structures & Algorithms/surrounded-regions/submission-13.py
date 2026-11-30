class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #BFS? O를 q에 넣고 검사할거라서 
        #M,X면 visited라는 뜻
        #O일때만 계속 탐색 
        m,n = len(board), len(board[0])
        move = [(0,1),(1,0),(-1,0),(0,-1)]
        q = deque()

        for i in range(m): #테두리의 O만 살려야함. 이게 핵심! 
            for j in range(n):
                if (i == 0 or i == m-1 or j==0 or j==n-1) and board[i][j] == "O":
                    q.append((i,j)) #q에 넣은것? 방문! 
                    board[i][j] = "M"

        while q:
            x,y = q.popleft()
            for dx,dy in move:
                _x,_y = x+dx, y+dy 
                if 0<=_x < m and 0<= _y<n and board[_x][_y] == "O":
                    board[_x][_y] = "M"
                    q.append((_x,_y))
     

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O": # x에 갖혀서 방문을 못한것 
                    board[i][j] = "X"
                elif board[i][j] == "M":
                    board[i][j] = "O"


