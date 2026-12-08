class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = {}
        res = 0
        start = 0
        maxf = 0
        for end in range(len(s)):
            chars[s[end]] = 1+chars.get(s[end],0)
            maxf = max(maxf,chars[s[end]])
            while (end-start+1) - maxf > k:
                chars[s[start]] -= 1
                start += 1
            res = max(res,(end-start+1))

        return res