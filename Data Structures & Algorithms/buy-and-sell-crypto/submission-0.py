class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = float("-inf")
        min_price = float("inf")

        for i, price in enumerate(prices):
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)


        return max_profit