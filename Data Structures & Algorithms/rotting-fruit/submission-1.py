class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROW = len(grid)
        COL = len(grid[0])
        DIR = [[1,0], [-1,0], [0,1], [0,-1]]
        healthy = 0
        rotten = deque()

        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 1:
                    healthy += 1
                elif grid[i][j] == 2:
                    rotten.append((i, j))

        time = 0
        hToR = 0

        while rotten and hToR < healthy:
            lvl = len(rotten)
            for f in range(lvl):
                curr = rotten.popleft()
                for d in DIR:
                    i, j = curr[0] + d[0], curr[1] + d[1]
                    if i >= 0 and i < ROW and j >= 0 and j < COL and grid[i][j] == 1:
                        grid[i][j] = 2
                        rotten.append((i, j))
                        hToR += 1
            time += 1
        
        return time if hToR == healthy else -1


        