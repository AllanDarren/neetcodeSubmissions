class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        islandCount = 0

        def bfs(r, c):
            queu = deque()
            queu.append((r,c))
            visited.add((r, c))
            directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

            while queu:
                node = queu.popleft()
                r, c = node[0], node[1]
                for rd, cd in directions:
                    nr, nc = r + rd, c + cd
                    if (nr <= len(grid) - 1) and nr >= 0 and (nc <= len(grid[0]) - 1) and nc >= 0:
                        if (nr, nc) not in visited and grid[nr][nc] == "1":
                            visited.add((nr, nc))
                            queu.append((nr, nc))
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in visited and grid[i][j] == "1":
                    islandCount += 1
                    bfs(i, j)

        return islandCount
                