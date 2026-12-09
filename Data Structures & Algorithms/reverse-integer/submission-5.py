class Solution:
    def reverse(self, x: int) -> int:
        sig = 1 if x > 0 else -1
        if x < -2**31 or x > 2**31 - 1:
            return 0
        output = 0 
        if x < 0:
            x = -x
        while x:
            if output > (2**31 - 1)//10 or (output == (2**31 - 1)//10 and x%10>7):
                return 0
            s = x%10
            output = output*10 + s
            x = x//10
        return output*sig