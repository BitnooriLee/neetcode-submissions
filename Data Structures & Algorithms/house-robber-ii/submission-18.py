class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def dp(lo,hi):
            prev,cur = 0, 0
            for x in nums[lo:hi]:
                prev,cur = cur, max(prev+x,cur)
            return cur

        return max(dp(0,len(nums)-1), dp(1,len(nums)))
        