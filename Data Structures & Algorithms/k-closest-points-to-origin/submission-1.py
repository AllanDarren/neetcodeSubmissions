class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #time complexity O(n -1 * logk) -> O(nlogk)
        # space complexiy O(k)
        distances = []
        heapq.heapify(distances)
        for x, y in points:
            dist = - math.sqrt(x**2 + y**2)
            heapq.heappush(distances, [dist, x, y])
            if len(distances) > k:
                heapq.heappop(distances)

        return [[x, y] for d, x, y in distances]
        


            




        