from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxq = deque()
        start = 0
        res = []
        for end in range(len(nums)):
            while maxq and nums[end] > nums[maxq[-1]]:
                maxq.pop()
            maxq.append(end)
            start = max(0,(end+1)-k)
            if maxq and start > maxq[0]:
                maxq.popleft()
            if (end-start+1) == k:
                res.append(nums[maxq[0]])
        return res