class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        def backtrack(start, path, tempsum):
            if tempsum == target:
                res.append(path[:])
            elif tempsum > target:
                return
            
            for i in range(start, len(nums)):
                path.append(nums[i])
                tempsum += nums[i]
                backtrack(i, path, tempsum)
                path.pop()
                tempsum -= nums[i]
            
        backtrack(0, [], 0)
        return res