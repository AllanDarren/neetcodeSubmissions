class Solution:
    actPerim = 0
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        MOVEMENTS = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        visited = set()
        res = 0

        def dfs(r, c):
            if (r, c) in visited:
                return

            visited.add((r, c))
            self.actPerim += 1
            for mov in MOVEMENTS:
                nr, nc = r + mov[0], c + mov[1]
                if nr >= 0 and nc >= 0 and nr < ROW and nc < COL and grid[nr][nc] == 1 and (nr, nc) not in visited:
                    dfs(nr, nc)

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1 and (r, c) not in visited:
                    self.actPerim = 0
                    dfs(r, c)
                    res = max(res, self.actPerim)

        return res


                
        
                
                


            

        