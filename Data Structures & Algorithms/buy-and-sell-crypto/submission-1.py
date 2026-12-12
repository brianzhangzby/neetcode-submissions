class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        prevmin = prices[0]
        for i in range(1, len(prices)):
            res = max(res, prices[i]-prevmin)
            prevmin = min(prevmin, prices[i])
        
        return res
