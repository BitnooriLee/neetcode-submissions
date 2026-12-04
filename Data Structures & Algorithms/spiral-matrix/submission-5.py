class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left,right = 0, len(matrix[0])-1
        top, bottom = 0, len(matrix)-1
        output = [] 
        # O(n)
        # l -> r
        # t -> b
        # r -> l
        # b -> t 
        while left<=right and bottom>=top:
            if (left<=right and bottom>=top):
                i = top
                for j in range(left, right+1):
                    output.append(matrix[i][j])
                top +=1
            if (bottom>=top and left<=right):
                j = right
                for i in range(top,bottom+1):
                    output.append(matrix[i][j])
                right-=1
            if (left<=right and bottom>=top):
                i = bottom
                for j in range(right, left-1,-1):
                    output.append(matrix[i][j])
                bottom -=1
            if (bottom>=top and left<=right):
                j = left
                for i in range(bottom,top-1,-1):
                    output.append(matrix[i][j])
                left+=1

        return output