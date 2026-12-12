class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, postfix, count = [1], ['0']*len(nums), 1
        res = []
        for i in range(1,len(nums)):
            prefix.append(nums[i-1]*count)
            count *= nums[i-1]
        
        count = 1
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                postfix[len(nums)-1] = 1
            else:
                postfix[i] = count*nums[i+1]
                count *= nums[i+1]

        for i in range(len(nums)):
            res.append(prefix[i]*postfix[i])
        return res