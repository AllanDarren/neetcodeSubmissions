class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        ROWS = len(grid)
        COLS = len(grid[0])
        DIR = [[1,0], [-1,0], [0,1] ,[0,-1]]
        islands = 0

        def dfs(i, j):
            if i < 0 or i > ROWS - 1 or j < 0 or j > COLS -1 or grid[i][j] == "0" or (i, j) in visited:
                return

            visited.add((i, j))

            for d in DIR:
                di, dj = i + d[0], j + d[1]
                dfs(di, dj)

        
        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) not in visited and grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
        
        return islands

        