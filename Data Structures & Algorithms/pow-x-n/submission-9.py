class Solution:
    def myPow(self, x: float, n: int) -> float:
        #trivial for ... n x^n-1*x O(n)

        # x^5 = x^2*x^2*x 임을 활용 O(logn)

        #홀수면 *x 
        #짝수면 *x^n 

        # 10 = 5*5 = 2*2+1 * 2*2+1 //하면 버림임, 홀수 res*=base, square base 

        
        if x == 0 :
            return 0
        if n == 0:
            return 1

        power = abs(n)
        res = 1
        base = x 
        while power > 0:
            if power % 2 == 1:
                res *=base
            base*=base
            power = power//2 
        
        return res if n > 0 else 1/res


            