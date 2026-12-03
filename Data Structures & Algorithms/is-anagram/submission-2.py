class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False 

        sVisited = {}

        for l in s:
            if l in sVisited:
                sVisited[l] += 1
            else:
                sVisited[l] = 1
        
        for l in t:
            if l not in sVisited: 
                return False
            else:
                sVisited[l] -= 1
        
        for count in sVisited.values():
            if count != 0:
                return False
            
            

        return True
        