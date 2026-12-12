# maxheap for first half
# minheap for second half

class MedianFinder:

    def __init__(self):
        self.firstmax = []
        self.secondmin = []


    def addNum(self, num: int) -> None:

        heapq.heappush(self.firstmax, -num)

        if self.firstmax and self.secondmin and -self.firstmax[0] > self.secondmin[0]:
            val = heapq.heappop(self.firstmax)
            heapq.heappush(self.secondmin, -val)

        if len(self.firstmax) > len(self.secondmin) + 1:
            val = heapq.heappop(self.firstmax)
            heapq.heappush(self.secondmin, -val)
        
        if len(self.secondmin) > len(self.firstmax) + 1:
            val = heapq.heappop(self.secondmin)
            heapq.heappush(self.firstmax, -val)
        
        print(self.firstmax, self.secondmin)
        



    def findMedian(self) -> float:
        if len(self.firstmax) == len(self.secondmin):
            return (self.secondmin[0] - self.firstmax[0]) / 2
        elif len(self.firstmax) > len(self.secondmin):
            return -self.firstmax[0]
        else:
            return self.secondmin[0]
        
        