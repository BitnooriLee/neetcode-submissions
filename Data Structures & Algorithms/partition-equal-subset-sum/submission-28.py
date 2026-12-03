class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # 몇개 선택해서 합이 sum//2가 되게? 
        # DP 합이 i가 되는 조합이 있나? 
        # O(n), O(n:sum//2)
        total = sum(nums)
        if total%2 != 0:
            return False
        total //=2 
        DP = [False] * (total+1)
        DP[0] = True

        for n in nums:
            for i in range(total,n-1,-1):  # 이미 사용한걸 또 카운트하게 됨  (n,total+1)로 하면 
                if DP[i-n]: 
                    DP[i] = True 

        return DP[total]

        