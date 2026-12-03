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
                    neybors = (r + rd, c + cd)
                    if (neybors[0] <= len(grid) - 1) and neybors[0] >= 0 and (neybors[1] <= len(grid[0]) - 1) and neybors[1] >= 0:
                        if neybors not in visited and grid[neybors[0]][neybors[1]] == "1":
                            visited.add(neybors)
                            queu.append(neybors)
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in visited and grid[i][j] == "1":
                    islandCount += 1
                    bfs(i, j)

        return islandCount
                