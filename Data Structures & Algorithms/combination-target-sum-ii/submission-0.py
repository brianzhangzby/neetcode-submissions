class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        nums.sort()

        def backtrack(path, nums, target, tempsum, start):
            if tempsum == target:
                res.append(path[:])
            elif tempsum > target:
                return
            
            for i in range(start, len(nums)):
                if nums[i] == nums[i-1] and i > start:
                    continue
                path.append(nums[i])
                tempsum += nums[i]
                backtrack(path, nums, target, tempsum, i+1)
                tempsum -= nums[i]
                path.pop()
        
        backtrack([], nums, target, 0, 0)
        return res

                     