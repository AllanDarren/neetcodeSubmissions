class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posSpeed = []

        for p, s in zip(position, speed):
            posSpeed.append((p,s))
        
        posSpeed.sort()
        
        carFleets = 0

        cur = posSpeed[-1]
        leadTime = 0
        curTime = (target - cur[0]) / cur[1]
        i = len(posSpeed) - 1

        while i >= 0:
            if curTime > leadTime:
                carFleets += 1
                leadTime = curTime

            i -= 1
            cur = posSpeed[i]
            curTime = (target - cur[0]) / cur[1]
        return carFleets

