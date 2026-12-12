class Solution:
    def rob(self, nums: List[int]) -> int:
        #Subinstance: OPT(i) = max you can rob at index i
        #Recurrence: At each step we rob or not rob
        #Rob -> OPT(i-2) + nums[i]
        #No Rob -> OPT(i-1)
        #Base case: OPT(0) = nums[0]
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i-2] + nums[i], dp[i-1])

        return max(dp) 