class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # tirivial copy, check i,j of 0 and every i,j 0
        # in the matrix, originally 0 ? or updated one? 
        # instead of update, save i,j 
        

        m,n = len(matrix), len(matrix[0])
        z_row = any(matrix[0][i] == 0 for i in range(n)) # 하나라도 있으면 True
        z_col = any(matrix[i][0] == 0 for i in range(m))

        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0 


        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][0] == 0 or matrix[0][j]==0:
                    matrix[i][j] = 0
        

        if z_col:
            for i in range(0,m):
                matrix[i][0] = 0 
        if z_row:
            for i in range(0,n):
                matrix[0][i] = 0 

        