class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # 9 1 4 2 3 3 7 : 4, 1 2 3 7 

        #DP로하면 뭘 저장? i 일때 +1 할지말지 알려면 이전의 최대값을 알아야함.. 
        # nums[i]로 끝나는 가장 긴 증가 부분 수열의 길이 V 
        # j < i, DP[j]+1 중 최대값 
        # res = max (DP)

        DP = [0] * (len(nums)+1)
        
        for i in range(len(nums)):
            mx = 1 
            for j in range(i):
                if nums[j] < nums[i]:
                    mx = max(mx, DP[j]+1)
            DP[i] = mx
        return max(DP)
                    