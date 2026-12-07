class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # max 3개 뛸 수 있으면 2개만 뛰어도 되나?
        # 가장 멀리 갈 수 있는 칸을 업뎃
        if len(nums) == 1:
            return True

        res = 0 
        for i in range(len(nums)):
            if res < i :
                return False
            res = max(res, i+nums[i])
        
        return res >= len(nums)-1