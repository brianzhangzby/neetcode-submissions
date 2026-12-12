class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #Sub: OPT(i) LIS at index i
        #Recurrence: 
        # All j < i, max(OPT(j) + 1)
        dp = [1] * len(nums)
        for i in range(1, len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j]+1)
        print(dp)
        return max(dp)