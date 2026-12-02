class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) <= 1:
            return 0
        water = 0
        l,r = 0, len(height)-1
        maxl, maxr = height[l],height[r]
        while l < r:
            if maxl < maxr:
                water += maxl-height[l]
                l += 1
                maxl = max(maxl,height[l])
            else:
                water += maxr - height[r]
                r -= 1
                maxr = max(maxr,height[r])
        return water
                