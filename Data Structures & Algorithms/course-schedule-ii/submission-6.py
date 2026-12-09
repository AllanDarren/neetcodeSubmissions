class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        clssToPre = defaultdict(set)
        for i in range(numCourses):
            clssToPre[i] = set()

        for ctp in prerequisites:
            clssToPre[ctp[0]].add(ctp[1])
        
        visit = set()
        order = set()
        realOrder = []

        def dfs(clss):
            if clss in order:
                
                return True

            if clss in visit:
                return False

            visit.add(clss)
            for pre in clssToPre[clss]:
                if not dfs(pre):
                    return False
                order.add(pre)

            visit.remove(clss)
            order.add(clss)
            realOrder.append(clss)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
            
        return realOrder

        