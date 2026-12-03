class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u, v, t in times:
            edges[u].append((v, t))
        
        visited = set()
        T = 0
        minheap = [(0, k)]

        while minheap:
            cur = heapq.heappop(minheap)
            if cur[1] in visited:
                continue
            visited.add(cur[1])
            T = max(T, cur[0])

            for v, t in edges[cur[1]]:
                heapq.heappush(minheap, (t + cur[0], v))
        return T if len(visited) == n else -1

        