class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #flip O(n) 다시 되돌리지 않게 범위 조절 j n//2
        #diagnal O(n) j i

        n = len(matrix)
        for i in range(n):
            for j in range(i):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
        for i in range(n):
            for j in range(n//2):
                matrix[i][j],matrix[i][n-1-j] = matrix[i][n-1-j], matrix[i][j]
     

       


            

        