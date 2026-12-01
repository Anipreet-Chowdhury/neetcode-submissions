class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            freq = [0]*26
            for char in word:
                freq[ord(char) - ord("a")] += 1
            t_freq = tuple(freq)
            if t_freq not in groups:
                groups[t_freq] = []
            groups[t_freq].append(word)
        return list(groups.values())