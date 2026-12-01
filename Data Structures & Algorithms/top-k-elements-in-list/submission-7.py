from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [None]*(len(nums)+1)
        counts = Counter(nums)
        for val,index in counts.items():
            if freq[index] is None:
                freq[index] = [val]
            else:
                freq[index].append(val)
        res = []
        for val in freq[::-1]:
            if val is not None:
                res += val
        return res[:k]