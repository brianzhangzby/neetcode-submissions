class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minheap = []
        for num in nums:
            if len(minheap) < k:
                heapq.heappush(minheap, num)
                continue
            
            if num > minheap[0]:
                heapq.heappushpop(minheap, num)
        
        return minheap[0]