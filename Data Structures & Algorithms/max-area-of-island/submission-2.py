class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIR = [[1,0], [-1, 0], [0, 1], [0, -1]]
        maxArea = 0

        def bfs(i, j):
            area = 0
            q = deque([(i, j)])
            grid[i][j] = 0

            while q:
                curr = q.popleft()
                area += 1

                for r, c in DIR:
                    ir, jc = curr[0] + r, curr[1] + c
                    if ir >= 0 and ir < ROWS and jc >= 0 and jc < COLS and grid[ir][jc] == 1:
                        q.append((ir, jc))
                        grid[ir][jc] = 0

            return area

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    maxArea = max(maxArea, bfs(i, j))
        
        return maxArea

        