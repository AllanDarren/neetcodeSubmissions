class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        res = 0
        visited = set()
        movement = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(pos):
            if pos in visited:
                return

            r, c = pos[0], pos[1]
            visited.add((r, c))
            for mov in movement:
                nr, nc = r + mov[0], c + mov[1]

                if nr >= 0 and nc >= 0 and nr < ROW and nc < COL and grid[nr][nc] == "1":
                    dfs((nr, nc))
        
        for i in range(ROW):
            for j in range(COL):
                if (i, j) not in visited and grid[i][j] == "1":
                    dfs((i, j))
                    res += 1
        return res


                
            



        