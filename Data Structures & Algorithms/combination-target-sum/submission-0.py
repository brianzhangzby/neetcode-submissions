class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []


        def backtrack(path, nums, target, tempsum, start):
            if tempsum == target:
                res.append(path[:])
            elif tempsum > target:
                return
            
            for i in range(start, len(nums)):
                path.append(nums[i])
                tempsum += nums[i]
                backtrack(path, nums, target, tempsum, i)
                tempsum -= nums[i]
                path.pop()
        
        backtrack([], nums, target, 0, 0)
        return res

                     