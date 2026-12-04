class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #m,n 0? 
        # merge, sort, nlogn
        # search? 

        # Aleft, Aright, Bleft, Bright 1 // 3, 2//4 max (Aleft,Bleft) min(Aright,Bright) 
        # min(Aright,Bright)

        A,B = nums1, nums2
        if len(A) > len(B):
            A,B = B,A # A is shorter 
        half = (len(A) + len(B))//2 #버림으로 처리 Aleft가 항상 짧음 
        l,r = 0, len(A)-1
        while True:
            i = (r-l)//2 + l 
            j = half - i - 2 # i+1 + j+1 == half 
            Aleft = A[i] if i>=0 else -float('inf')
            Aright = A[i+1] if i+1 <len(A) else float('inf')
            Bleft = B[j] if j>=0 else -float('inf')
            Bright = B[j+1] if j+1 <len(B) else float('inf')

            if Aleft <= Bright and Bleft <= Aright:
                if (len(A) + len(B))%2 == 0:
                    return (max(Aleft,Bleft) + min(Aright,Bright))/2.0
                else:
                    return min(Aright,Bright)
            elif Aleft > Bright:
                r = i - 1
            else:
                l = i + 1  
        return -1 