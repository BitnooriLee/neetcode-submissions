class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # gas max에서 시작 0으로 어떻게 돌아가지?
        if sum(gas) < sum(cost):
            return -1
        cur = 0 
        position = 0 

        for i in range(len(gas)):
            cur += (gas[i] - cost[i]) 

            if cur < 0:
                cur = 0 
                position = i+1

        return position
        