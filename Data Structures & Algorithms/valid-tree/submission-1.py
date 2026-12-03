class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return True

        nToNb = {}
        visited = set()
        stack = []

        for nNb in edges:
            if nNb[0] not in nToNb:
                nToNb[nNb[0]] = [nNb[1]]
            else:
                nToNb[nNb[0]].append(nNb[1])

            if nNb[1] not in nToNb:
                nToNb[nNb[1]] = [nNb[0]]
            else:
                nToNb[nNb[1]].append(nNb[0])
        
        stack = []
        stack.append((edges[0][0], None))
        while stack:
            node = stack.pop()
            if node[0] in visited:
                return False
            visited.add(node[0])

            for nei in nToNb[node[0]]:
                if nei != node[1]:
                    stack.append((nei, node[0]))
        return len(visited) == n
             


        