class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        #dfs(buying, i)는 “i번째 날, 지금 사야 하는 상태인지”에서 끝까지 갈 때 만들 수 있는 최대 이익입니다.
        #선택은 두 가지뿐입니다. 사야 하면 오늘 사거나(-prices[i], 다음은 파는 상태) 쉬고, 팔아야 하면 오늘 팔거나(+prices[i], 쿨다운이라 i+2, 다음은 사는 상태) 쉽니다. 
        #  0, 1, 2에서 계속 쉬면 (True, 3)이고, 0에서 사고 1에서 팔아도 쿨다운 다음이 (True, 3) 이후
        # 미래의 선택을 모르니 끝까지가서 돌아오면서 체크 

        dp = {} # (buying,i): i부터의 최대 이익 profit 

        def dfs(buying,i):
            if i >= len(prices):
                return 0
            if (buying,i) in dp:
                return dp[(buying,i)]
            if buying:
                buy = dfs(not buying, i+1) - prices[i] #샀으니, 다음은 팔아야함 
                cooldown = dfs(buying, i+1)
                dp[(buying,i)] = max(buy, cooldown)
            if not buying:
                sell = dfs(not buying, i+2) + prices[i]#팔았으니 하루 cooldown, 살 수 있는 날이 i+2
                cooldown =  dfs(buying, i+1)
                dp[(buying,i)] = max(sell, cooldown)
            return dp[(buying,i)]

        return dfs(True,0)


        
