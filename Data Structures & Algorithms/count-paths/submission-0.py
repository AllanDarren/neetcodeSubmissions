class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        paths = 0
        mem = {}

        def dfs(i, j):
            if (i, j) == (m - 1, n - 1):
                return 1
            
            if i > m - 1 or j > n - 1:
                return 0
            
            if (i, j) in mem:
                return mem[(i, j)]
            
            mem[(i, j)] = dfs(i + 1, j) + dfs(i, j + 1)

            return mem[(i, j)]

        return dfs(0, 0)


                
              




                    

        