class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #DP
        # O(len(coins)*amount)) O(amount)
        DP = [float('inf')]*(amount+1) # 그 금액을 만드는데 필요한 동전 수 
        DP[0] = 0 
        
        for coin in coins:
            for i in range(coin,amount+1):
                DP[i] = min( DP[i], DP[i-coin]+1)

        return DP[amount] if DP[amount] != float('inf') else -1
            

        