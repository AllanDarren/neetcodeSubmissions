class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        #[[0,1,0]]
        # [0,1,0]
        ROW = len(grid)
        COL = len(grid[0])
        DIR = [[1,0], [-1,0], [0,1], [0,-1]]
        visited = set()
        perimeter = 0
        def outGrid(i, j):
            if i < 0 or i >= ROW or j < 0 or j >= COL:
                return True
            return False
            

        def dfs(i, j):
            nonlocal perimeter
            if outGrid(i, j):
                return 
            
            visited.add((i, j))

            for d in DIR:
                i1, j1 = i + d[0], j + d[1]
                if grid[i][j] == 1 and (outGrid(i1,j1) or grid[i1][j1] == 0):
                    perimeter += 1
                
                if (i1, j1) not in visited:
                    dfs(i1, j1)

        dfs(0, 0)
        return perimeter


        