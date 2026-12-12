class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxp = minp = res = nums[0]
        for num in nums[1:]:
            temp = maxp
            maxp = max(num, num*maxp, num*minp)
            minp = min(num, num*temp, num*minp)
            res = max(maxp, res)
        return res

