class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(currsum, start, path):
            if currsum == target:
                res.append(path[:])
            elif currsum > target:
                return

            for i in range(start, len(nums)):
                currsum += nums[i]
                path.append(nums[i])
                backtrack(currsum,i, path)
                path.pop()
                currsum -= nums[i]
        
        backtrack(0, 0, [])
        return res