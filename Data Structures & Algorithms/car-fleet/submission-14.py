class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #tar-pos / speed : arrival time 
        # arrival time 이 더 빠르면, 중간에 만난다 
        # 충돌: 뒤에 위치한 차가 앞차보다 arrival time이 작으면 -> stack pop or stack에 안넣음?
        # 차 위치를 target 과 가까운쪽에서부터 보면 stk이 굳이는 필요없음 
        stk = []

        for p,s in sorted(zip(position, speed), reverse=True):
            if not stk or stk[-1] < (target - p)/s:
                stk.append((target - p)/s)

        return len(stk)


        
        
        