class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        clsToPre = {}
        visited = set()
        for clsPre in prerequisites:
            if clsPre[0] not in clsToPre:
                clsToPre[clsPre[0]] = [clsPre[1]]
                if clsPre[1] not in clsToPre:
                    clsToPre[clsPre[1]] = []
            else:
                clsToPre[clsPre[0]].append(clsPre[1])
                if clsPre[1] not in clsToPre:
                    clsToPre[clsPre[1]] = []

        def dfs(cls):
            if cls in visited:
                return False
            
            if not clsToPre[cls]:
                return True

            visited.add(cls)

            for pre in clsToPre[cls]:
                if not dfs(pre):
                    return False
            clsToPre[cls] = []
            visited.remove(cls)
            return True

        for clsPre in prerequisites:
            if not dfs(clsPre[0]):
                return False
        return True


            

        

            
                



        