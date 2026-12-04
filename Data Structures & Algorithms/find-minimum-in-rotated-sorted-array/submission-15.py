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
            # 
            if nums[m] > nums[r]:
                l = m + 1 
            else:
                r = m 
        return nums[r]
        
        