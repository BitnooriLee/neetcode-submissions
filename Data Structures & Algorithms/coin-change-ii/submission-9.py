class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i] i를 만드는 방법, 동전의 수가 아님 

        #coins에서, [1,2,3]에서 1만 있을때, 만들수있는것, 2가 있을때 만들수 있는것.. 
        #이미 된 방법에 이 동전을 더한다 

        dp = [0] * (amount+1)
        dp[0] =1 #아무 동전도 안쓰는건 1가지 

        for coin in coins:
            for i in range(coin,amount+1):
                dp[i] += dp[i-coin]
        
        return dp[amount]

