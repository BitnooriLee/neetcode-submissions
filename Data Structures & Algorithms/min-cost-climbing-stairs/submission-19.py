class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        output = [0]*(len(cost)+1)
        output[0] = 0
        output[1] = 0
        for i in range(2,len(cost)+1):
            output[i] = min(output[i-2]+cost[i-2],output[i-1]+cost[i-1])

        return output[-1]