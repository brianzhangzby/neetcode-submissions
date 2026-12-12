class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2
            time = 0
            for i in piles:
                time += math.ceil(i / mid)
            if time > h:
                left = mid + 1
            else:
                right = mid
        
        return right
            
        

        
