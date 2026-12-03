class Solution:
    def trap(self, height: List[int]) -> int:
    # i에서 찰 수 있는 물: min(leftmax, rightmax) - height[i]
    
        l,r = 0, len(height)-1
        leftmax,rightmax = height[l], height[r]
        output = 0
        while(l<r):
            if leftmax < rightmax:
                output += leftmax - height[l]
                l+=1 
                leftmax = max(leftmax,height[l])
            else:
                output += rightmax - height[r]
                r -= 1
                rightmax = max(rightmax,height[r])


        return output