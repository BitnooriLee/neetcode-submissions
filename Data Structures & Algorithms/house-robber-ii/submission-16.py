class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0],nums[1])

        def dp(arrs):
            if len(arrs) == 1:
                return arrs[0]
            if len(arrs) == 2:
                return max(arrs[0],arrs[1])
            
            d = [0] * (len(arrs))
            d[0] = arrs[0]
            d[1] = max(arrs[0], arrs[1])

            for i in range(2,len(arrs)):
                d[i] = max(arrs[i]+d[i-2], d[i-1])
            return d[-1]


        return max(dp(nums[:len(nums)-1]), dp(nums[1:]))
            



        