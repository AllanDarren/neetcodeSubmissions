class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        classToPre = {i: set() for i in range(numCourses)}
        for pre in prerequisites:
            classToPre[pre[0]].add(pre[1])
        
        visit = set()
        verified = set()
        def dfsTakeClasses(clss):
            if clss in verified:
                return True
            if clss in visit:
                return False

            visit.add(clss)

            for pre in classToPre[clss]:
                 if not dfsTakeClasses(pre):
                    return False

            verified.add(clss)
            visit.remove(clss)
            
            return True

        
        for i in range(numCourses):
            if not dfsTakeClasses(i):
                return False
            
        return True
