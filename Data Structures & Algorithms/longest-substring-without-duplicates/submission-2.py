class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        start = 0
        charset = set()
        for i in range(len(s)):
            while s[i] in charset:
                charset.remove(s[start])
                start += 1
            res = max(res, (i-start+1))
            charset.add(s[i])
        return res