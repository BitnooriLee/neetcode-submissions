class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 파이썬 무한히 올라감. 32비트로 잘라야함.MASK, MAX (양수의 max, 맨 첫번째 비트가 1이면) 
        mask = 0xffffffff
        max_int = 0x7fffffff
        
        while b!=0:
            carry = (a&b) << 1
            a = (a^b) & mask # sum without carry
            b = carry & mask

        return a if a <= max_int else ~(a^mask)