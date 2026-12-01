class Solution:
    def climbStairs(self, n: int) -> int:
        a1,a2 =1,1

        for i in range(1,n):
            tmp = a1+a2 
            a2 = a1
            a1 = tmp


        return a1



        