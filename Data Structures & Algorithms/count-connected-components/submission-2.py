class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        nodeToNei = {i: [] for i in range(n)}
        for a, b in edges:
            nodeToNei[a].append(b)
            nodeToNei[b].append(a)

        visited = set()
        def dfs(node):
            stack = [node]
            while stack:
                node = stack.pop()
                visited.add(node)
                for nei in nodeToNei[node]:
                    if nei not in visited:
                        stack.append(nei)

        res = 0
        for node in range(n):
            if node in nodeToNei:
                if node not in visited: 
                    dfs(node)
                    res += 1


        return res
            

                







        