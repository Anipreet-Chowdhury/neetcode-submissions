class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        els = sorted(list(zip(position,speed)), key=lambda x:[-x[0],x[1]])
        fleets = []
        for p,s in els:
            fleets.append((target-p)/s)
            while len(fleets) >= 2 and fleets[-1] <= fleets[-2]:
                fleets.pop()
        return len(fleets)