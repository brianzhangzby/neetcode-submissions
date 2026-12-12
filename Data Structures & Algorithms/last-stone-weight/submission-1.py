import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = [-i for i in stones]
        print(stones)
        heapq.heapify(maxheap)
        print(maxheap)

        while len(maxheap) > 1:
            first = heapq.heappop(maxheap)
            second = heapq.heappop(maxheap)
            if abs(first) > abs(second):
                heapq.heappush(maxheap, (first-second))
            print(maxheap)
        if len(maxheap) == 0:
            return 0
        return -maxheap[0]