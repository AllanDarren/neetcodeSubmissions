class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        tasksCount = [0] * 26
        for t in tasks:
            tasksCount[ord("Z") - ord(t)] += 1
        
        maxHeap = [-c for c in tasksCount if c > 0]
        heapq.heapify(maxHeap)

        q = deque([])
        time = 0
        
        while maxHeap or q:
            time += 1
            if maxHeap:
                curr = heapq.heappop(maxHeap) + 1
                q.append([curr, time + n]) if curr < 0 else None

            if q and q[0][1] == time:
                curr = q.popleft()
                heapq.heappush(maxHeap, curr[0])
        
        return time


        

        