class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 2pointer, sort! 
        # not duplicate? nums[i-1] == nums[i], j도 마찬가지 

        nums.sort()
        res = []
        l = 0
        while(l<len(nums)):
            while l > 0 and l<len(nums)-1 and nums[l-1] == nums[l]:
                l+=1 
            target = -nums[l]
            j,k = l+1, len(nums)-1
            while(j<k):
                if nums[j] + nums[k] == target:
                    res.append([nums[l],nums[j],nums[k]])
                    j+=1
                    k-=1
                    while j < k and nums[j-1] == nums[j]:
                        j+=1
                    while j < k and nums[k+1] == nums[k]:
                        k-=1
                elif nums[j] + nums[k] > target:
                    k-=1
                else:
                    j+=1
            l+=1    
        return res 

        