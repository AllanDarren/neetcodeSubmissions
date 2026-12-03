class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # sort stones -> [2,2,3,4,6] -> [2,2,3,2] -> [2,2,2,3] O(n^2logn)

        # maxHeap O(nlogn)
        maxReady = []
        for n in stones:
            maxReady.append(-n)
        

        heapq.heapify(maxReady)
        
        while len(maxReady) > 1:
            x = heapq.heappop(maxReady)
            y = heapq.heappop(maxReady)

            if x < y:
                heapq.heappush(maxReady, x - y)
        
        return abs(maxReady[0]) if maxReady else 0



        