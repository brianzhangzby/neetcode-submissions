class Solution:

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def getdistance(x, y):
            return (x**2 + y**2) ** 0.5

        distances = []
        heapq.heapify_max(distances)
        for point in points:
            distance = getdistance(point[0], point[1])
            if len(distances) < k:
                heapq.heappush_max(distances, (distance, [point[0], point[1]]))
                continue
            
            if distance < distances[0][0]:
                heapq.heappushpop_max(distances, (distance, [point[0], point[1]]))
        
        res = []
        while len(distances) > 0:
            res.append(heapq.heappop_max(distances)[1])
        
        return res

        
        
