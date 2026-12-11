class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courseToPre = {i : set() for i in range(numCourses)}
        for cToPre in prerequisites:
            courseToPre[cToPre[0]].add(cToPre[1])
        
        visit = set()
        completed = set()
        res = []
        def dfs(cls):
            if cls in completed:
                return True
            
            if cls in visit:
                return False
            
            visit.add(cls)
            for pre in courseToPre[cls]:
                if not dfs(pre):
                    return False
            
            completed.add(cls)
            res.append(cls)
            visit.remove(cls)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return res