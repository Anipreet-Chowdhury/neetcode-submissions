class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for index in range(0,len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[index]:
                pindex = stack.pop()
                res[pindex] = index-pindex
            stack.append(index)
        return res