class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area = 0 
        stack = []
        h = heights + [0]
        for index,height in enumerate(h):
            start = index
            while stack and stack[-1][1] > height:
                pindex,pheight = stack.pop()
                area = max(area,pheight*(index-pindex))
                start = pindex
            stack.append([start,height])
        return area