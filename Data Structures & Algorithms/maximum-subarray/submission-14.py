class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #누적 + 현재 > 0 계속, 아니면 update
        if len(nums) == 1:
            return nums[0]
        res = nums[0]
        acc = nums[0]

        for i in range(1,len(nums)):
            if acc > 0:
                acc += nums[i]   
            else:
                acc = nums[i]
            res = max(res,acc)

        return res 