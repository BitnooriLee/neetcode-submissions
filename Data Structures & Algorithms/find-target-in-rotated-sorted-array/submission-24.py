class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #unique? 
        # not exist? -1 

        # xxxxoooo 
        # l,r m == target, m > target, m < target 
        # xxx vs ooo 인지 먼저? 

        # 3 4 5 6 1 2     target = 1, m = 5, target < m, 더 작은 구간을 봐야함. nums[l]이랑 target 비교? nums[l]이랑 m 비교? 

        # 구간먼저 정하고, 그 구간에 target이 있는지 체크 
        l,r = 0, len(nums)-1

        while(l<=r): #원소가 1개 남았을때도 포함해서 
            m = (r-l)//2 + l 
            if target == nums[m]:
                return m 
            if nums[l] <= nums[m]: # 원소가 2개일때, l==m 
                if nums[l] <= target < nums[m]:
                    r = m-1 
                else:
                    l = m+1
            else: 
                if nums[m] < target <= nums[r]:
                    l = m+1
                else:
                    r = m-1
        
        return -1 
