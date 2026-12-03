class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        heapq.heapify(distances)
        for x, y in points:
            dist = - math.sqrt(x**2 + y**2)
            heapq.heappush(distances, (dist, x, y))
            if len(distances) > k:
                heapq.heappop(distances)

        return [[t[1], t[2]] for t in distances]
        


            




        