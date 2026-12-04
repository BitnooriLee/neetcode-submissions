class Solution:
    def findMin(self, nums: List[int]) -> int:
        #findMin -> rotated xxxooo first in o 
        #O(n) min update
        #O(logn) Binary Search 
        # n in nums unique? 

        if len(nums) == 1:
            return nums[0]
        l,r = 0, len(nums)-1

        while (l<r):
            m = (r-l)//2 + l 
            # m 이 x 구간일때 
            if nums[m] > nums[r]:
                l = m + 1
            # m 이 o 구간일때, r 도 가능한 값임  
            else:
                r = m 
        return nums[r] #종료는 l = r 일때? 
        
        