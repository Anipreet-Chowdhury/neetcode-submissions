from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        wlen = len(s1)
        sub = Counter(s1)
        start = 0
        for end in range(len(s2)):
            while (end-start+1) > wlen:
                if s2[start] in sub:
                    sub[s2[start]] += 1
                start += 1
            sub[s2[end]] -= 1
            if set(sub.values()) == {0}:
                return True
        
        return False