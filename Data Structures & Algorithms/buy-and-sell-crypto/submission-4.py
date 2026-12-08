class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mprof = 0
        cur, nxt = 0,1
        while nxt < len(prices):
            if prices[cur] < prices[nxt]:
                mprof = max(mprof,prices[nxt]-prices[cur])
                nxt += 1
            else:
                cur = nxt
                nxt += 1
        return mprof