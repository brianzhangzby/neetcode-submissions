class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Subinstance would be min cost at index j
        # at each step: we come from either 1 or 2 before
        # we take the min cost between those 2
        # OPT(j) = min(OPT(j-1), OPT(j-2))
        dp = [0]*len(cost)
        dp[0], dp[1] = cost[0], cost[1]
        for i in range(2, len(cost)):
            dp[i] = min(dp[i-1], dp[i-2]) + cost[i]

        return min(dp[-1], dp[-2])
