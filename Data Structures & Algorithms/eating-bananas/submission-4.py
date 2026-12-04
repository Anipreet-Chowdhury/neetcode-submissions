class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        k = max(piles)
        while l <= r:
            m = (r+l)//2
            banana_time = sum(math.ceil(i/m) for i in piles)
            if banana_time <= h:
                k = min(k,m)
                r = m-1
            else:
                l = m+1
        return k