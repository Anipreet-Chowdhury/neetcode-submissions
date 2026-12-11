class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        wlen = len(s1)
        sub = {}
        for char in s1:
            sub[char] = sub.get(char,0) + 1
        start = 0
        freq = {}
        for end in range(len(s2)):
            while (end-start+1) > wlen:
                if s2[start] in freq:
                    freq[s2[start]] -= 1
                    if freq[s2[start]] == 0:
                        del freq[s2[start]]
                start += 1
            freq[s2[end]] = freq.get(s2[end],0) + 1
            if freq == sub:
                return True
        
        return False