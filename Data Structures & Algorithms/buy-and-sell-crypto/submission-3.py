class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mprof = 0
        for i in range(len(prices)):
            cur = i+1
            while cur < len(prices):
                mprof = max(mprof,prices[cur] - prices[i])
                cur += 1
        return mprof