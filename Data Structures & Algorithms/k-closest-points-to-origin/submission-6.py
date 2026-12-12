class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def find_distance(x, y):
            return (x**2+y**2)**0.5
        
        # we want keep maxheap of size k

        maxheap = []
        for point in points:
            distance = find_distance(point[0], point[1])
            if len(maxheap) < k:
                heapq.heappush(maxheap, (-distance, [point[0], point[1]]))
            else:
                heapq.heappush(maxheap, (-distance, [point[0], point[1]]))
                heapq.heappop(maxheap)
        
        res = []
        for item in maxheap:
            res.append(item[1])

        return res
