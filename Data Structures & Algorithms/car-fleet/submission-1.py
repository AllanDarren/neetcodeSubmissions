class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posSpeed = []

        for p, s in zip(position, speed):
            posSpeed.append((p,s))
        
        posSpeed.sort()
        
        carFleets = 0

        cur = posSpeed[-1]
        curTime = (target - cur[0]) / cur[1]
        i = len(posSpeed) - 1
        while i >= 0:
            if (target - posSpeed[i][0]) / posSpeed[i][1] <= curTime:
                carFleets += 1
                i -= 1
                while i >= 0 and (target - posSpeed[i][0]) / posSpeed[i][1] <= curTime:
                    i -= 1
                cur = posSpeed[i]
                curTime = (target - cur[0]) / cur[1]
        return carFleets

