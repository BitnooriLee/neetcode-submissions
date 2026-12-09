class Solution:
    def checkValidString(self, s: str) -> bool:
        #보통이면 stk인데.. *을 어떻게 처리할 것인지
        #o_max, o_min 열린괄호의 최대갯수, 최소갯수로 정의

        o_max,o_min = 0,0 
        for ch in s:
            if ch == "(":
                o_max+=1
                o_min+=1
            elif ch == ")":
                o_max-=1
                o_min-=1
            elif ch == "*":
                o_max+=1
                o_min-=1 #최대는 더크게 최소는 더 작게 
            else:
                return False
            if o_max < 0:
                return False
            if o_min < 0:
                o_min = 0 #닫힌 괄도대신 ""로 취급

        return o_min == 0 #짝이 맞으려면 
                


        