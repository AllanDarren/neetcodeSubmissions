class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # time O(n * m) space O(n * m)
        ROW = len(obstacleGrid)
        COL = len(obstacleGrid[0])
        mem = {}

        def dfs(i, j):
            if i > ROW - 1 or j > COL - 1 or obstacleGrid[i][j] == 1:
                return 0
            
            if i == ROW - 1 and j == COL - 1:
                return 1
            
            if (i, j) in mem:
                return mem[(i, j)]

            mem[(i, j)] = dfs(i + 1, j) + dfs(i, j + 1)

            return mem[(i, j)]
            
        return dfs(0, 0)
        
        