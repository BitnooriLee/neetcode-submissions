class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = mn = res = nums[0]
        
        for i in range(1,len(nums)):
            x = nums[i]
            _mx = max(x, mx*x, mn*x)
            _mn = min(x, mn*x, mx*x)
            mx,mn = _mx,_mn
            res = max(_mx, res)
        return res