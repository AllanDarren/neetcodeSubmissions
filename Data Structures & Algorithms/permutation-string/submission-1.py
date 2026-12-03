class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Code = {}
        for c in s1:
            if c not in s1Code:
                s1Code[c] = 1
            else:
                s1Code[c] += 1
        
        l = 0
        s2length = len(s1)
        while l <= (len(s2) - 1) - (len(s1) - 1):
            windowCode = {}
            for r in range(l, l + s2length):
                if s2[r] not in windowCode:
                    windowCode[s2[r]] = 1
                else:
                    windowCode[s2[r]] += 1

            if windowCode == s1Code:
                return True
            
            l += 1

        return False




        