class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        DIR = [[1,0], [-1,0], [0,1], [0,-1]]
        visited = set()
        perimeter = 0

        def dfs(i, j):
            nonlocal perimeter
            visited.add((i, j))
            if i < 0 or i >= ROW or j < 0 or j >= COL:
                return 

            for d in DIR:
                i1, j1 = i + d[0], j + d[1]
                if grid[i][j] == 1 and (i1 < 0 or i1 >= ROW or j1 < 0 or j1 >= COL or grid[i1][j1] == 0):
                    perimeter += 1
                
                if (i1, j1) not in visited:
                    dfs(i1, j1)

        dfs(0, 0)
        return perimeter


        