from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxq = deque()
        start = 0
        res = []
        for end in range(len(nums)):
            while maxq and nums[end] > maxq[-1][0]:
                maxq.pop()
            maxq.append([nums[end],end])
            start = max(0,(end+1)-k)
            if maxq and start > maxq[0][1]:
                maxq.popleft()
            if (end-start+1) == k:
                res.append(maxq[0][0])
        return res