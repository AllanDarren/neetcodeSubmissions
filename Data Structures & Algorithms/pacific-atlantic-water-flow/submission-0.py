class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        nRow = len(heights)
        nCol = len(heights[0])
        res = []
        def dfs(r, c):
            stack = []
            visited = set()
            stack.append((r,c))
            directions = [[1,0], [-1, 0], [0, 1], [0, -1]]
            res = set()
            
            while stack:
                tile = stack.pop()
                for d in directions:
                    rd, cd = tile[0] + d[0],  tile[1] + d[1]
                    pCond = rd < 0 or cd < 0
                    if pCond:
                        res.add("P")
                    
                    aCond = (rd > (nRow - 1)) or (cd > nCol - 1)
                    if aCond:
                        res.add("A")
                    if not pCond and not aCond:
                        if (rd, cd) not in visited and heights[rd][cd] <= heights[tile[0]][tile[1]]:
                            stack.append((rd, cd))
                            visited.add((rd, cd))

            if "A" in res and "P" in res:
                return True
            
            return False
            
        for i in range(nRow):
            for j in range(nCol):
                if dfs(i, j):
                    res.append([i, j])
        
        return res

            

            
            
                


        