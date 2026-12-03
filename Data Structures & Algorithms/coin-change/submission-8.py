class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #DP
        # amount till previous, check if take the coin ?
        # O(n) O(n)
        # o i, o i+1, x i+1 , #min of coins 
        coins.sort(reverse=True)
        DP = [float('inf')]*(amount+1) # 그 금액을 만드는데 필요한 동전 수 
        DP[0] = 0 
        
        for coin in coins:
            for i in range(coin,amount+1):
                DP[i] = min( DP[i], DP[i-coin]+1)

        return DP[amount] if DP[amount] != float('inf') else -1
            

        