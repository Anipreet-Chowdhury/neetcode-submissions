class Solution:
    def minWindow(self, s: str, t: str) -> str:
        have = 0
        tfreq = {}
        wfreq = {}
        start = 0
        minstr = None
        for char in t:
            tfreq[char] = tfreq.get(char,0) + 1
        need = len(tfreq)
        for end in range(len(s)):
            wfreq[s[end]] = wfreq.get(s[end],0) + 1
            if s[end] in tfreq and wfreq[s[end]] == tfreq[s[end]]:
                have += 1
            while have == need:
                if minstr is None:
                    minstr = s[start:end+1]
                elif minstr is not None and len(minstr) > (end-start+1):
                    minstr = s[start:end+1]
                wfreq[s[start]] -= 1
                if s[start] in tfreq and wfreq[s[start]] < tfreq[s[start]]:
                    have -= 1
                start += 1
        if minstr is None:
            return ""
        return minstr

        