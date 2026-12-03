class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        DIR = [[1,0], [-1,0], [0,1], [0,-1]]
        visited = set()
        perimeter = 0
            

        def dfs(i, j):
            nonlocal perimeter
            if i < 0 or i >= ROW or j < 0 or j >= COL or grid[i][j] == 0:
                perimeter += 1
                return
            
            visited.add((i, j))

            for d in DIR:
                i1, j1 = i + d[0], j + d[1]
                if (i1, j1) not in visited:
                    dfs(i1, j1)


        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 1:
                    dfs(i, j)
                    return perimeter


        