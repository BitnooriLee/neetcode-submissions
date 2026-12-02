class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #O(n) -> 정렬안됨
        # 시작점일때만 센다 

        seen = set(nums)
        res = 0

        for n in nums:
            cur = n
            if cur-1 not in seen:
                while cur+1 in seen:
                    cur += 1
            res = max(res, cur-n+1)

        return res
                
                

        