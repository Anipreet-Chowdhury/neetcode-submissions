class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        uniq = set(nums)
        for num in uniq:
            if num-1 in uniq:
                continue
            ct = num+1
            seq = 1
            while ct in uniq:
                ct += 1
                seq += 1
            max_len = max(max_len,seq)
        return max_len