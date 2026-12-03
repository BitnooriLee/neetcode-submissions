class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stk = []
        #stk 시작점, 높이 
        for i,h in enumerate(heights):
            start = i
            while stk and stk[-1][1] >= h:
                idx, height = stk.pop()
                res = max(res, (i-idx)*height)
                start = idx 
            stk.append((start,h))

        for i,h in stk:
            res = max(res, (len(heights)-i)*h)

        return res 