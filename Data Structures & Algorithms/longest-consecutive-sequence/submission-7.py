class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        uniq = set(nums)
        seq = 1
        for num in uniq:
            if num-1 in uniq:
                continue
            while num+1 in uniq:
                num += 1
                seq += 1
            max_len = max(max_len,seq)
            seq = 1
        return max_len